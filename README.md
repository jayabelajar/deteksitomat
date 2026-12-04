# Hasil CNN Kematangan Tomat

## Hasil eksperimen
- Data akhir: 856 crop seimbang. Split aktual: train 70.09%, validation 14.95%, test 14.95%.
- Test: 128 crop. Akurasi: 98.44%. ROC-AUC Matang: 0.9951.
- Checkpoint terbaik berdasarkan validation loss: epoch 11.
- CNN 128 × 128 RGB, Conv 16/32/64, ReLU, MaxPooling, Flatten, Dense 2, Softmax. Parameter: 56,354.

## Jalankan Streamlit
Ekstrak ZIP. Buka terminal di folder hasil yang berisi app.py. Gunakan Python 3.12.

```shell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Unggah foto satu tomat. Dua contoh yang dapat digunakan tersedia di folder contoh.
Folder model, app.py, inferensi.py, dan requirements.txt diperlukan saat deploy.
Folder DatasetTomat, grafik, tabel dan contoh dapat disimpan untuk laporan eksperimen.

## Berkas laporan
- DatasetTomat: crop RGB 128 × 128 yang dipakai, dikelompokkan menurut split dan label.
- grafik: distribusi dataset, contoh data, kurva akurasi dan loss, confusion matrix, ROC dan contoh inferensi.
- tabel: Excel evaluasi, CSV detail dan manifest dengan referensi foto sumber, koordinat crop dan hash piksel.
- model: checkpoint .keras, metadata input dan urutan kelas, serta ringkasan arsitektur.

## Metode dan batas penggunaan
Dataset sumber berupa foto lapangan. Potongan buah dibuat dari anotasi bounding box.
Label full_ripened menjadi Matang dan green menjadi Mentah. Setengah matang dikeluarkan.
Pembagian baru menargetkan 70/15/15, mengelompokkan foto sumber dan kemiripan dHash,
lalu menyeimbangkan tiap bagian 1:1 dengan downsampling. Hasil test mengukur performa
pada crop dari dataset ini. Foto dari jenis tomat, kamera atau lokasi lain perlu validasi tambahan.
Implementasi Colab memakai TensorFlow/Keras dengan arsitektur yang diadaptasi dari panduan MATLAB.

## Sumber data dan atribusi
Rahim, U. F., & Rahman, M. M. (2026). OpenField-BD-Tomato-Maturity-Detection Dataset.
Zenodo. https://doi.org/10.5281/zenodo.20176021
Distribusi Parquet: https://huggingface.co/datasets/Project-AgML/tomato_adaptive_yolov8_detection (revisi 569155d156c444bcbeb39d716e48027c9d46e771).
Lisensi data: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/
Perubahan pada data: crop, resize, penghapusan duplikat, pengelompokan split dan downsampling.
