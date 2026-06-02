from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from PIL import Image
import io

app = Flask(__name__)
CORS(app)

# carregar modelo treinado
model = tf.keras.models.load_model("model/cnn_model.h5")

class_names = ["bike", "carro", "moto"]

IMG_SIZE = (128, 128)

def prepare_image(image):
    image = image.resize(IMG_SIZE)
    image = np.array(image)
    image = image / 255.0
    image = np.expand_dims(image, axis=0)
    return image

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "Nenhuma imagem enviada"}), 400

    file = request.files["file"]
    image = Image.open(io.BytesIO(file.read())).convert("RGB")

    processed = prepare_image(image)
    prediction = model.predict(processed)

    index = np.argmax(prediction)
    result = class_names[index]

    return jsonify({
        "prediction": result,
        "confidence": float(np.max(prediction))
    })

@app.route("/")
def home():
    return "API da CNN rodando!"

if __name__ == "__main__":
    app.run(debug=True)

    from flask_cors import CORS
CORS(app)