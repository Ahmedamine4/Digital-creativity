"""
Artwork 2 – OOP Shape System
Technique: Object-Oriented Design
Base class Shape with subclasses Circle, Square, Triangle.
Each has draw(), recolor(), reposition() methods.
"""
import random, math, io, base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

PALETTES = {
    'pastel':  ['#FFD1DC','#FFDFD3','#FFF9C4','#C8E6C9','#BBDEFB','#E1BEE7'],
    'vibrant': ['#FF6B6B','#FFE66D','#4ECDC4','#45B7D1','#96CEB4','#FF8B94'],
    'neon':    ['#FF00FF','#00FFFF','#39FF14','#FF4500','#FF1493','#FFFF00'],
    'earth':   ['#8B4513','#D2691E','#CD853F','#DEB887','#F4A460','#BC8F5F'],
}

# ── Base class ────────────────────────────────────────────────────────────────
class Shape:
    def __init__(self, x, y, size, color, alpha):
        self.x, self.y = x, y
        self.size = size
        self.color = color
        self.alpha = alpha

    def recolor(self, palette):
        self.color = random.choice(palette)

    def reposition(self, xlim=(0,10), ylim=(0,10)):
        self.x = random.uniform(*xlim)
        self.y = random.uniform(*ylim)

    def draw(self, ax):
        raise NotImplementedError

# ── Subclasses ────────────────────────────────────────────────────────────────
class CircleShape(Shape):
    def draw(self, ax):
        fill = random.random() > 0.35
        c = mpatches.Circle((self.x, self.y), self.size,
                             color=self.color, alpha=self.alpha, fill=fill,
                             linewidth=random.uniform(0.8, 2.5))
        ax.add_patch(c)

class SquareShape(Shape):
    def draw(self, ax):
        fill = random.random() > 0.35
        angle = random.uniform(0, 45)
        s = self.size
        # Rotated rectangle using a polygon
        cx, cy = self.x, self.y
        rad = math.radians(angle)
        corners = [
            (cx - s*math.cos(rad) + s*math.sin(rad),
             cy - s*math.sin(rad) - s*math.cos(rad)),
            (cx + s*math.cos(rad) + s*math.sin(rad),
             cy + s*math.sin(rad) - s*math.cos(rad)),
            (cx + s*math.cos(rad) - s*math.sin(rad),
             cy + s*math.sin(rad) + s*math.cos(rad)),
            (cx - s*math.cos(rad) - s*math.sin(rad),
             cy - s*math.sin(rad) + s*math.cos(rad)),
        ]
        poly = mpatches.Polygon(corners, closed=True, color=self.color,
                                alpha=self.alpha, fill=fill,
                                linewidth=random.uniform(0.8, 2))
        ax.add_patch(poly)

class TriangleShape(Shape):
    def draw(self, ax):
        fill = random.random() > 0.35
        angle_offset = random.uniform(0, 2 * math.pi)
        pts = [(self.x + self.size * math.cos(2*math.pi*i/3 + angle_offset),
                self.y + self.size * math.sin(2*math.pi*i/3 + angle_offset))
               for i in range(3)]
        tri = mpatches.Polygon(pts, closed=True, color=self.color,
                               alpha=self.alpha, fill=fill,
                               linewidth=random.uniform(0.8, 2))
        ax.add_patch(tri)

# ── Factory ───────────────────────────────────────────────────────────────────
def make_shape(shape_type, palette):
    x = random.uniform(0.5, 9.5)
    y = random.uniform(0.5, 9.5)
    size = random.uniform(0.12, 1.1)
    color = random.choice(palette)
    alpha = random.uniform(0.25, 0.85)

    if shape_type == 'circle':
        return CircleShape(x, y, size, color, alpha)
    elif shape_type == 'square':
        return SquareShape(x, y, size, color, alpha)
    elif shape_type == 'triangle':
        return TriangleShape(x, y, size, color, alpha)
    else:  # mixed
        cls = random.choice([CircleShape, SquareShape, TriangleShape])
        return cls(x, y, size, color, alpha)

# ── Generate ──────────────────────────────────────────────────────────────────
def generate(num_shapes=60, palette='pastel', shape_type='mixed'):
    colors = PALETTES.get(palette, PALETTES['pastel'])
    bg = '#0f0f1f'

    fig, ax = plt.subplots(figsize=(8, 6), dpi=120)
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.axis('off')

    # Draw a subtle grid background
    for i in np.arange(0, 10.5, 1):
        ax.axhline(i, color='#ffffff', alpha=0.04, linewidth=0.5)
        ax.axvline(i, color='#ffffff', alpha=0.04, linewidth=0.5)

    shapes = [make_shape(shape_type, colors) for _ in range(num_shapes)]
    for s in shapes:
        s.draw(ax)

    # Connecting lines to show relationships between shapes
    if len(shapes) >= 2:
        for _ in range(num_shapes // 4):
            a, b = random.sample(shapes, 2)
            ax.plot([a.x, b.x], [a.y, b.y],
                    color=random.choice(colors), alpha=0.1, linewidth=0.6)

    plt.tight_layout(pad=0)
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', facecolor=bg)
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()
