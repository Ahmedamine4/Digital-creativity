"""
Artwork 1 – Geometric Composition
Technique: loops, randomness, conditionals
Generates circles, lines, and polygons with varied color/size/density.
"""
import random, math, io, base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle, Polygon, FancyArrowPatch
import numpy as np

PALETTES = {
    'vibrant': ['#FF6B6B','#FFE66D','#4ECDC4','#45B7D1','#96CEB4','#FF8B94','#A8E6CF'],
    'pastel':  ['#FFD1DC','#FFDFD3','#FFF9C4','#C8E6C9','#BBDEFB','#E1BEE7','#F8BBD0'],
    'neon':    ['#FF00FF','#00FFFF','#FF4500','#39FF14','#FF1493','#7DF9FF','#FFFF00'],
    'earth':   ['#8B4513','#D2691E','#CD853F','#DEB887','#F4A460','#BC8F5F','#A0522D'],
    'mono':    ['#FFFFFF','#CCCCCC','#AAAAAA','#888888','#555555','#333333','#111111'],
}

def generate(num_shapes=80, palette='vibrant', bg_dark=True):
    colors = PALETTES.get(palette, PALETTES['vibrant'])
    bg_color = '#0a0a14' if bg_dark else '#f8f8f8'

    fig, ax = plt.subplots(figsize=(8, 6), dpi=120)
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.axis('off')

    for _ in range(num_shapes):
        shape_type = random.choice(['circle', 'polygon', 'line', 'rect'])
        color = random.choice(colors)
        alpha = random.uniform(0.2, 0.85)

        if shape_type == 'circle':
            x, y = random.uniform(0, 10), random.uniform(0, 10)
            r = random.uniform(0.1, 1.5)
            fill = random.random() > 0.4
            c = Circle((x, y), r, color=color, alpha=alpha,
                        fill=fill, linewidth=random.uniform(0.5, 2))
            ax.add_patch(c)

        elif shape_type == 'polygon':
            n = random.randint(3, 8)
            cx, cy = random.uniform(1, 9), random.uniform(1, 9)
            r = random.uniform(0.2, 1.2)
            angle_offset = random.uniform(0, 2 * math.pi)
            pts = [(cx + r * math.cos(2*math.pi*i/n + angle_offset),
                    cy + r * math.sin(2*math.pi*i/n + angle_offset))
                   for i in range(n)]
            poly = Polygon(pts, closed=True, color=color, alpha=alpha,
                           fill=random.random() > 0.3)
            ax.add_patch(poly)

        elif shape_type == 'line':
            x1, y1 = random.uniform(0, 10), random.uniform(0, 10)
            length = random.uniform(0.3, 3.5)
            angle = random.uniform(0, 2 * math.pi)
            x2 = x1 + length * math.cos(angle)
            y2 = y1 + length * math.sin(angle)
            lw = random.uniform(0.5, 3)
            ax.plot([x1, x2], [y1, y2], color=color, alpha=alpha, linewidth=lw)

        else:  # rect
            x, y = random.uniform(0, 9), random.uniform(0, 9)
            w, h = random.uniform(0.2, 2), random.uniform(0.2, 2)
            fill = random.random() > 0.4
            r = patches.Rectangle((x, y), w, h, color=color, alpha=alpha, fill=fill,
                                   linewidth=random.uniform(0.5, 2))
            ax.add_patch(r)

    # Add decorative connecting lines between random points
    pts = [(random.uniform(0, 10), random.uniform(0, 10)) for _ in range(12)]
    for i in range(len(pts)):
        for j in range(i+1, len(pts)):
            if random.random() > 0.7:
                ax.plot([pts[i][0], pts[j][0]], [pts[i][1], pts[j][1]],
                        color=random.choice(colors), alpha=0.12, linewidth=0.5)

    plt.tight_layout(pad=0)
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', facecolor=bg_color)
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()
