from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps, UnidentifiedImageError

from inferensi import classify_image, load_classifier

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Kematangan Tomat", page_icon="🍅")
st.title("Klasifikasi Kematangan Tomat")
st.write("Unggah foto dengan satu tomat sebagai fokus utama.")

@st.cache_resource
def classifier():
    return load_classifier(ROOT)

uploaded = st.file_uploader("Foto tomat", type=["jpg", "jpeg", "png", "webp"])
if uploaded is not None:
    try:
        with Image.open(uploaded) as opened:
            image = ImageOps.exif_transpose(opened).convert("RGB")
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        st.error("Gambar tidak dapat dibaca. Pilih file JPG, PNG, atau WEBP yang valid.")
        st.stop()

    model, config = classifier()
    scores = classify_image(image, model, config)
    label = max(scores, key=scores.get)
    image_column, result_column = st.columns([1, 1])
    with image_column:
        st.image(image, caption="Foto yang diunggah")
    with result_column:
        st.metric("Prediksi", label)
        for name, score in scores.items():
            st.progress(score, text=f"{name} · {score:.1%}")
        st.caption("Persentase menunjukkan skor keluaran model.")
