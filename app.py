from flask import Flask, render_template, request, jsonify
import os
import random

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['image']

    if file.filename == '':
        return jsonify({"error": "Empty filename"}), 400

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # 🔥 Dummy AI logic (replace later with YOLO)
    breeds = ["Golden Retriever", "Labrador", "German Shepherd", "Persian Cat"]
    diseases = ["None", "Mange", "Cataract", "Obesity"]

    result = {
        "breed": random.choice(breeds),
        "confidence": round(random.uniform(70, 98), 2),
        "health_score": random.randint(60, 95),
        "disease": random.choice(diseases),
        "image_url": filepath
    }

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)