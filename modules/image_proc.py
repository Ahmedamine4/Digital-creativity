"""
Image Manipulation Module
Effects: grayscale, sepia, neon, glitch, pixelate, invert, watercolor, edges
Tools: Pillow + OpenCV
"""
import io, base64, random
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance


def apply_effect(file_storage, effect='grayscale'):
    """Apply a creative effect to an uploaded image. Returns base64 PNG."""
    img = Image.open(file_storage.stream).convert('RGB')
    img = _resize(img, max_dim=800)

    dispatch = {
        'grayscale':  _grayscale,
        'sepia':      _sepia,
        'neon':       _neon,
        'glitch':     _glitch,
        'pixelate':   _pixelate,
        'invert':     _invert,
        'watercolor': _watercolor,
        'edges':      _edges,
    }
    fn = dispatch.get(effect, _grayscale)
    result = fn(img)
    return _to_b64(result)


def _resize(img, max_dim=800):
    w, h = img.size
    if max(w, h) > max_dim:
        scale = max_dim / max(w, h)
        img = img.resize((int(w*scale), int(h*scale)), Image.LANCZOS)
    return img


def _to_b64(img):
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()


def _grayscale(img):
    return ImageOps.grayscale(img).convert('RGB')


def _sepia(img):
    arr = np.array(img, dtype=np.float32)
    r = arr[:,:,0]; g = arr[:,:,1]; b = arr[:,:,2]
    nr = np.clip(r*0.393 + g*0.769 + b*0.189, 0, 255)
    ng = np.clip(r*0.349 + g*0.686 + b*0.168, 0, 255)
    nb = np.clip(r*0.272 + g*0.534 + b*0.131, 0, 255)
    sepia = np.stack([nr, ng, nb], axis=2).astype(np.uint8)
    return Image.fromarray(sepia)


def _neon(img):
    # Boost saturation, sharpen edges, add glow
    img = ImageEnhance.Color(img).enhance(3.5)
    img = ImageEnhance.Contrast(img).enhance(1.6)
    edges = img.filter(ImageFilter.FIND_EDGES)
    edges = ImageEnhance.Brightness(edges).enhance(3.0)
    # Blend original with edge glow
    result = Image.blend(img, edges, alpha=0.45)
    return result


def _glitch(img):
    arr = np.array(img)
    h, w = arr.shape[:2]
    out = arr.copy()
    # Channel shift: shift R channel left, B channel right
    shift_r = random.randint(5, 25)
    shift_b = random.randint(5, 20)
    out[:,:,0] = np.roll(arr[:,:,0], shift_r, axis=1)
    out[:,:,2] = np.roll(arr[:,:,2], -shift_b, axis=1)
    # Random horizontal line glitches
    for _ in range(random.randint(8, 25)):
        y = random.randint(0, h-1)
        offset = random.randint(-60, 60)
        out[y] = np.roll(out[y], offset, axis=0)
    # Random rectangle block corruption
    for _ in range(random.randint(3, 8)):
        y1 = random.randint(0, h - 20)
        y2 = y1 + random.randint(2, 12)
        x1 = random.randint(0, w - 40)
        x2 = x1 + random.randint(10, 50)
        out[y1:y2, x1:x2] = np.random.randint(0, 255, (y2-y1, x2-x1, 3), dtype=np.uint8)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def _pixelate(img, block=18):
    w, h = img.size
    small = img.resize((w // block, h // block), Image.BOX)
    return small.resize((w, h), Image.NEAREST)


def _invert(img):
    return ImageOps.invert(img)


def _watercolor(img):
    # Soften + boost color → painted look
    img = img.filter(ImageFilter.SMOOTH_MORE)
    img = img.filter(ImageFilter.SMOOTH_MORE)
    img = ImageEnhance.Color(img).enhance(1.8)
    img = ImageEnhance.Contrast(img).enhance(0.85)
    # Slight posterization
    img = ImageOps.posterize(img, 5)
    img = img.filter(ImageFilter.SMOOTH)
    return img


def _edges(img):
    try:
        import cv2
        arr = np.array(img)
        gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 60, 160)
        # Colorize: edges white on dark bg
        colored = np.zeros_like(arr)
        colored[:,:,0] = edges  # red channel
        colored[:,:,1] = edges // 2
        colored[:,:,2] = 200 * (edges > 0)
        return Image.fromarray(colored.astype(np.uint8))
    except ImportError:
        # Fallback to Pillow
        gray = ImageOps.grayscale(img)
        edges = gray.filter(ImageFilter.FIND_EDGES)
        edges = ImageEnhance.Brightness(edges).enhance(3.0)
        return edges.convert('RGB')
