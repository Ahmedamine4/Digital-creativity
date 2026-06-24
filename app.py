from flask import Flask, render_template, request, send_file, jsonify, url_for
import os, io, base64

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# ── Home ──────────────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return render_template('home.html')

# ── Gallery ───────────────────────────────────────────────────────────────────
@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

# ── Generative Art ────────────────────────────────────────────────────────────
@app.route('/generative')
def generative():
    return render_template('generative.html')

@app.route('/api/art/geometric', methods=['POST'])
def art_geometric():
    from modules.art_geometric import generate
    data = request.get_json(silent=True) or {}
    img_b64 = generate(
        num_shapes=int(data.get('num_shapes', 80)),
        palette=data.get('palette', 'vibrant'),
        bg_dark=data.get('bg_dark', True)
    )
    return jsonify({'image': img_b64})

@app.route('/api/art/oop', methods=['POST'])
def art_oop():
    from modules.art_oop import generate
    data = request.get_json(silent=True) or {}
    img_b64 = generate(
        num_shapes=int(data.get('num_shapes', 60)),
        palette=data.get('palette', 'pastel'),
        shape_type=data.get('shape_type', 'mixed')
    )
    return jsonify({'image': img_b64})

@app.route('/api/art/fractal', methods=['POST'])
def art_fractal():
    from modules.art_fractal import generate
    data = request.get_json(silent=True) or {}
    img_b64 = generate(
        depth=int(data.get('depth', 5)),
        palette=data.get('palette', 'fire'),
        angle=float(data.get('angle', 25))
    )
    return jsonify({'image': img_b64})

# ── Data Visualization ────────────────────────────────────────────────────────
@app.route('/dataviz')
def dataviz():
    return render_template('dataviz.html')

@app.route('/api/dataviz', methods=['POST'])
def api_dataviz():
    from modules.data_viz import generate
    data = request.get_json(silent=True) or {}
    img_b64 = generate(style=data.get('style', 'wave'))
    return jsonify({'image': img_b64})

# ── Image Manipulation ────────────────────────────────────────────────────────
@app.route('/image')
def image_tool():
    return render_template('image_tool.html')

@app.route('/api/image/process', methods=['POST'])
def api_image_process():
    from modules.image_proc import apply_effect
    file = request.files.get('image')
    effect = request.form.get('effect', 'grayscale')
    if not file:
        return jsonify({'error': 'No image uploaded'}), 400
    img_b64 = apply_effect(file, effect)
    return jsonify({'image': img_b64})

# ── Download helper ───────────────────────────────────────────────────────────
@app.route('/download', methods=['POST'])
def download():
    data = request.get_json()
    img_data = base64.b64decode(data['image'].split(',')[-1])
    buf = io.BytesIO(img_data)
    buf.seek(0)
    return send_file(buf, mimetype='image/png',
                     as_attachment=True, download_name='artwork.png')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
