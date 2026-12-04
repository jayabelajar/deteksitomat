import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps


def load_classifier(project_path):
    folder = Path(project_path) / "model"
    config = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    model = tf.keras.models.load_model(folder / "Model_Tomat_CNN.keras", compile=False)
    return model, config


def classify_image(image, model, config):
    image = ImageOps.exif_transpose(image).convert("RGB")
    height, width = config["input_size"][:2]
    image = image.resize((width, height), Image.Resampling.BILINEAR)
    # Normalisasi 0–1 sudah menjadi bagian dari model.
    pixels = np.asarray(image, dtype=np.float32)[None, ...]
    probabilities = model(pixels, training=False).numpy()[0]
    return dict(zip(config["classes"], map(float, probabilities), strict=True))
