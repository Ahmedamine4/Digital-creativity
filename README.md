# Interactive Generative Studio

**Digital Creativity using Python — ENSA Tangier, Fall 2025**  
*Pr. Ibn El Ahrache*

A Flask-based creative web application featuring generative art, data-driven visualization, and image manipulation.

---

## Installation

```bash
# 1. Clone or unzip the project
cd studio

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Open your browser at **http://localhost:5000**

---

## Project Structure

```
studio/
├── app.py                  # Flask application & routes
├── requirements.txt
├── modules/
│   ├── art_geometric.py    # Artwork 1: Geometric compositions
│   ├── art_oop.py          # Artwork 2: OOP shape system
│   ├── art_fractal.py      # Artwork 3: Recursive fractal tree
│   ├── data_viz.py         # Data visualization module
│   └── image_proc.py       # Image manipulation module
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── generative.html
│   ├── dataviz.html
│   ├── image_tool.html
│   └── gallery.html
├── static/
│   ├── css/style.css
│   └── js/main.js
├── uploads/                # Uploaded user images (runtime)
└── outputs/                # Generated outputs (runtime)
```

---

## Modules

### 1. Generative Art Collection
Three distinct artworks accessible at `/generative`:

| Artwork | Technique | Key Libraries |
|---------|-----------|---------------|
| Geometric Composition | Loops, randomness, conditionals | Matplotlib, random |
| OOP Shape System | Classes: `Shape → Circle/Square/Triangle` | Matplotlib |
| Fractal Tree | Recursion, parametric branching | Matplotlib, math |

All artworks support real-time parameter tuning (number of shapes, palette, depth, angle) and PNG download.

### 2. Data-Driven Visualization
Located at `/dataviz`. Uses simulated monthly weather data for Tangier (temperature, humidity, wind, precipitation). Four artistic styles:
- **Wave Landscape** — layered fill curves
- **Heatmap Texture** — bicubic-interpolated color grid
- **Radial Chart** — spider/radar of all variables
- **Artistic Bars** — gradient-colored bars + rain overlay

**Pipeline:** Pandas → NumPy → Matplotlib/custom colormaps

### 3. Image Manipulation
Located at `/image`. Upload any image and apply:

| Effect | Method |
|--------|--------|
| Grayscale | Pillow `ImageOps` |
| Sepia | Matrix color transform |
| Neon Glow | Saturation boost + edge blend |
| Glitch | Channel shift + line corruption |
| Pixelate | Downscale + nearest upscale |
| Invert | Pillow `ImageOps.invert` |
| Watercolor | Smooth + posterize |
| Edge Detection | OpenCV Canny / Pillow fallback |

---

## Libraries Used

- **Flask** — web framework, routing, file upload
- **Matplotlib** — all generative art rendering
- **Pandas / NumPy** — data loading and transformation
- **Pillow (PIL)** — image filters and pixel manipulation
- **OpenCV** — edge detection and advanced effects
- **Jinja2** — HTML templating (bundled with Flask)

---

## Grading Checklist

- [x] Generative art with loops & conditionals
- [x] OOP-based generative art (Shape class hierarchy)
- [x] Interactive parameters (palette, shape count, depth, angle)
- [x] Data-driven artistic visualization (4 styles)
- [x] Image manipulation with 8 effects + file upload
- [x] Flask app with home, gallery, module pages
- [x] Download buttons (PNG) on all modules
- [x] README with installation and explanations
