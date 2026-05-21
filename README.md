# Electricity Price Prediction — Deep Learning Regression

A deep learning regression project that predicts electricity prices based on historical demand and time-based features using a Keras neural network, with a Streamlit web application for real-time price estimation.

---

## English

### About

This project trains a neural network to predict electricity market prices from historical consumption and time data. Engineered features such as hour-of-day, day-of-week, and lagged consumption values are fed into a deep learning regression model. Both a Keras `.h5` model and a joblib-serialized model are saved and served through a Streamlit app for interactive price predictions.

### Features

- Regression: predicts electricity market price
- Time-based feature engineering: hour, day, month, lag features
- Dual saved models: `electricity_price_model.h5` (Keras) and `electricity_price_model.joblib`
- Streamlit web app for real-time price estimation

### Dataset

| File | Size | Status |
|---|---|---|
| `electricity.csv` | 3.86 MB | ✅ Included |

Historical electricity consumption and price data with time-indexed records.

### Model Architecture / Tech Stack

```
Time-Series Features (hour, day, month, lag values)
→ Feature Engineering + Normalization
→ Dense Neural Network (Keras)
→ Predicted Electricity Price
```

**Tech Stack:** Python · TensorFlow/Keras · scikit-learn · pandas · NumPy · joblib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Requirements

```
tensorflow
numpy
pandas
scikit-learn
matplotlib
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, tarihsel tüketim ve zaman verilerinden elektrik piyasası fiyatlarını tahmin etmek için bir sinir ağı eğitir. Günün saati, haftanın günü ve gecikmeli tüketim değerleri gibi mühendislik özellikleri, bir derin öğrenme regresyon modeline beslenir. Hem Keras `.h5` modeli hem de joblib ile serileştirilmiş model kaydedilerek Streamlit uygulamasıyla sunulur.

### Özellikler

- Regresyon: elektrik piyasası fiyatı tahmini
- Zaman tabanlı özellik mühendisliği: saat, gün, ay, gecikme özellikleri
- İki kaydedilmiş model: `electricity_price_model.h5` (Keras) ve `electricity_price_model.joblib`
- Gerçek zamanlı fiyat tahmini için Streamlit web uygulaması

### Veri Seti

| Dosya | Boyut | Durum |
|---|---|---|
| `electricity.csv` | 3,86 MB | ✅ Dahil |

Zaman indeksli kayıtlarla tarihsel elektrik tüketimi ve fiyat verisi.

### Model Mimarisi / Teknoloji Yığını

```
Zaman Serisi Özellikleri (saat, gün, ay, gecikme değerleri)
→ Özellik Mühendisliği + Normalizasyon
→ Yoğun Sinir Ağı (Keras)
→ Tahmin Edilen Elektrik Fiyatı
```

**Teknoloji Yığını:** Python · TensorFlow/Keras · scikit-learn · pandas · NumPy · joblib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Gereksinimler

```
tensorflow
numpy
pandas
scikit-learn
matplotlib
streamlit
joblib
```
