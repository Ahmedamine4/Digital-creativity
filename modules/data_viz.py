"""
Data-Driven Creative Visualization
Dataset: simulated monthly weather data for Tangier
Styles: wave landscape, heatmap, radial, artistic bars
"""
import io, base64
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from matplotlib.colors import LinearSegmentedColormap


def make_dataset():
    """Simulated monthly weather data for Tangier."""
    months = ['Jan','Feb','Mar','Apr','May','Jun',
              'Jul','Aug','Sep','Oct','Nov','Dec']
    np.random.seed(42)
    temp     = [13,14,16,18,21,24,27,28,26,22,17,14]   # °C avg
    humidity = [79,76,72,67,63,58,53,56,64,72,77,80]   # %
    wind     = [14,13,12,11,10,9,8,9,10,12,14,15]       # km/h
    rain     = [68,52,44,32,15,4,1,2,16,42,62,74]       # mm

    df = pd.DataFrame({
        'month': months,
        'temp': temp,
        'humidity': humidity,
        'wind': wind,
        'rain': rain
    })
    return df


def generate(style='wave'):
    df = make_dataset()
    bg = '#060610'

    if style == 'wave':
        return _wave_landscape(df, bg)
    elif style == 'heatmap':
        return _heatmap_texture(df, bg)
    elif style == 'radial':
        return _radial_chart(df, bg)
    else:
        return _artistic_bars(df, bg)


def _to_b64(fig, bg):
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', facecolor=bg, dpi=130)
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()


def _wave_landscape(df, bg):
    """Temperature & rain as layered wave landscape."""
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor(bg); ax.set_facecolor(bg)

    x = np.linspace(0, len(df)-1, 300)
    temp_i = np.interp(x, range(len(df)), df['temp'])
    rain_i = np.interp(x, range(len(df)), df['rain'])
    hum_i  = np.interp(x, range(len(df)), df['humidity'])

    # Multi-layer fills
    ax.fill_between(x, 0, rain_i / 10, alpha=0.5,
                    color='#3caaff', label='Precipitation (scaled)')
    ax.fill_between(x, 0, hum_i / 15, alpha=0.35,
                    color='#6fffd4', label='Humidity (scaled)')
    ax.fill_between(x, 0, temp_i / 5, alpha=0.5,
                    color='#ff8c42', label='Temperature (scaled)')

    # Glowing lines on top
    ax.plot(x, temp_i / 5, color='#ffcc44', lw=2.5, alpha=0.9)
    ax.plot(x, rain_i / 10, color='#7ec8e3', lw=1.8, alpha=0.8)

    ax.set_xticks(range(len(df))); ax.set_xticklabels(df['month'], color='#aaa')
    ax.tick_params(colors='#aaa'); ax.spines[:].set_visible(False)
    ax.yaxis.set_visible(False)

    ax.set_title('Tangier Weather — Wave Landscape', color='#ddd',
                 fontsize=14, pad=14, fontweight='bold')
    legend = ax.legend(facecolor='#13132a', edgecolor='#333', labelcolor='#ccc',
                       loc='upper right', fontsize=9)

    return _to_b64(fig, bg)


def _heatmap_texture(df, bg):
    """12×4 heatmap: months × weather variables."""
    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor(bg); ax.set_facecolor(bg)

    variables = ['temp', 'humidity', 'wind', 'rain']
    data = df[variables].values.T  # shape (4, 12)

    # Normalize each row independently for visual contrast
    norm = (data - data.min(axis=1, keepdims=True)) / \
           (data.max(axis=1, keepdims=True) - data.min(axis=1, keepdims=True) + 1e-9)

    cmap = LinearSegmentedColormap.from_list('studio',
        ['#060610','#3c006f','#7c00ff','#ff6fad','#ffee55','#ffffff'])

    im = ax.imshow(norm, aspect='auto', cmap=cmap, interpolation='bicubic')

    ax.set_yticks(range(4))
    ax.set_yticklabels(['Temperature','Humidity','Wind','Precipitation'],
                        color='#ccc', fontsize=10)
    ax.set_xticks(range(12))
    ax.set_xticklabels(df['month'], color='#ccc', fontsize=9)
    ax.tick_params(colors='#555', length=0)
    for spine in ax.spines.values(): spine.set_visible(False)

    ax.set_title('Tangier Weather — Heatmap Texture', color='#ddd',
                 fontsize=14, pad=14, fontweight='bold')
    plt.colorbar(im, ax=ax, fraction=0.03, pad=0.02).ax.yaxis.set_tick_params(color='#888', labelcolor='#888')

    return _to_b64(fig, bg)


def _radial_chart(df, bg):
    """Spider/radar chart of all 4 variables."""
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor(bg); ax.set_facecolor(bg)

    N = len(df)
    angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
    angles += angles[:1]

    colors_map = {'temp':'#ff8c42','humidity':'#6fffd4','wind':'#7c6fff','rain':'#3caaff'}

    for col, color in colors_map.items():
        vals = np.array(df[col].tolist(), dtype=float)
        vals_norm = (vals - vals.min()) / (vals.max() - vals.min() + 1e-9)
        vals_closed = np.append(vals_norm, vals_norm[0])
        ax.plot(angles, vals_closed, color=color, lw=2, label=col.capitalize())
        ax.fill(angles, vals_closed, color=color, alpha=0.12)

    ax.set_thetagrids(np.degrees(angles[:-1]), df['month'], color='#ccc', fontsize=9)
    ax.tick_params(colors='#555')
    ax.set_yticklabels([]); ax.grid(color='#ffffff', alpha=0.08)
    for spine in ax.spines.values(): spine.set_color('#333')

    ax.set_title('Tangier Weather — Radial Chart', color='#ddd',
                 fontsize=14, pad=20, fontweight='bold')
    ax.legend(loc='upper right', bbox_to_anchor=(1.35, 1.1),
              facecolor='#13132a', edgecolor='#333', labelcolor='#ccc', fontsize=9)

    return _to_b64(fig, bg)


def _artistic_bars(df, bg):
    """Temperature bars with gradient colors and rain overlay."""
    fig, ax = plt.subplots(figsize=(10, 6))
    ax2 = ax.twinx()
    fig.patch.set_facecolor(bg); ax.set_facecolor(bg)

    x = np.arange(len(df))
    norm = plt.Normalize(df['temp'].min(), df['temp'].max())
    cmap = LinearSegmentedColormap.from_list('temp', ['#3caaff','#7c6fff','#ff8c42','#ff2020'])

    bars = ax.bar(x, df['temp'], color=[cmap(norm(t)) for t in df['temp']],
                  width=0.6, alpha=0.85, zorder=3)

    # Rain as line overlay
    ax2.plot(x, df['rain'], color='#6fffd4', lw=2.5, marker='o',
             markersize=5, alpha=0.85, label='Rain (mm)', zorder=4)
    ax2.fill_between(x, 0, df['rain'], color='#6fffd4', alpha=0.12)

    ax.set_xticks(x); ax.set_xticklabels(df['month'], color='#ccc')
    ax.tick_params(colors='#888'); ax2.tick_params(colors='#6fffd4')
    ax.set_ylabel('Temperature (°C)', color='#ccc', fontsize=10)
    ax2.set_ylabel('Rain (mm)', color='#6fffd4', fontsize=10)
    for spine in ax.spines.values(): spine.set_color('#333')
    for spine in ax2.spines.values(): spine.set_color('#333')
    ax.set_facecolor(bg)

    ax.set_title('Tangier Weather — Artistic Bars', color='#ddd',
                 fontsize=14, pad=14, fontweight='bold')

    # Subtle horizontal grid
    ax.yaxis.grid(True, color='#ffffff', alpha=0.05, linestyle='--')
    ax.set_axisbelow(True)

    ax2.legend(facecolor='#13132a', edgecolor='#333', labelcolor='#ccc',
               loc='upper right', fontsize=9)

    return _to_b64(fig, bg)
