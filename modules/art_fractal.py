"""
Artwork 3 – Recursive Fractal Tree
Technique: recursion, L-system-style branching
Depth-colored branches, parametric angle and palette.
"""
import io, base64, math, random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

PALETTES = {
    'fire':   ['#ff4500','#ff6a00','#ff8c00','#ffa500','#ffcc00','#ffee55'],
    'forest': ['#1a4a1a','#2d7a2d','#3aaa3a','#5ccc5c','#80ee80','#a0ffb0'],
    'neon':   ['#ff00ff','#cc00ff','#7700ff','#0044ff','#00ccff','#00ffcc'],
    'ice':    ['#a8d8ea','#c9f0ff','#e8f8ff','#b0e0ff','#7ec8e3','#0099cc'],
}

def draw_branch(ax, x, y, angle, length, depth, max_depth, palette, branch_angle):
    if depth == 0 or length < 0.5:
        return

    # Color mapped to depth
    color_idx = int((depth / max_depth) * (len(palette) - 1))
    color = palette[color_idx]
    lw = max(0.5, depth * 0.6)
    alpha = 0.5 + 0.5 * (depth / max_depth)

    x2 = x + length * math.cos(math.radians(angle))
    y2 = y + length * math.sin(math.radians(angle))
    ax.plot([x, x2], [y, y2], color=color, linewidth=lw, alpha=alpha, solid_capstyle='round')

    # Random variation for organic feel
    jitter = random.uniform(-5, 5)
    shrink = random.uniform(0.65, 0.78)

    # Left branch
    draw_branch(ax, x2, y2, angle + branch_angle + jitter, length * shrink,
                depth - 1, max_depth, palette, branch_angle)
    # Right branch
    draw_branch(ax, x2, y2, angle - branch_angle - jitter, length * shrink,
                depth - 1, max_depth, palette, branch_angle)

    # Occasional third branch for richness
    if depth > max_depth // 2 and random.random() > 0.6:
        draw_branch(ax, x2, y2, angle + random.uniform(-branch_angle/2, branch_angle/2),
                    length * shrink * 0.8, depth - 1, max_depth, palette, branch_angle)


def generate(depth=5, palette='fire', angle=25):
    colors = PALETTES.get(palette, PALETTES['fire'])
    bg = '#060610'

    fig, ax = plt.subplots(figsize=(8, 8), dpi=120)
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    ax.set_xlim(-15, 15)
    ax.set_ylim(-2, 22)
    ax.axis('off')

    # Ground glow
    for i in range(5):
        ax.fill_between([-15, 15], [-0.3 - i*0.15]*2, [-0.3 - (i+1)*0.15]*2,
                        color=colors[0], alpha=0.04)

    # Draw main trunk and tree
    random.seed(None)
    draw_branch(ax, 0, 0, 90, 6.5, depth, depth, colors, angle)

    # Mirror/symmetry ghost at low opacity
    if depth >= 4:
        for offset in [-8, 8]:
            draw_branch(ax, offset, -1, 90, 4, max(2, depth - 2), depth, colors, angle + 5)

    plt.tight_layout(pad=0)
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', facecolor=bg)
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()
