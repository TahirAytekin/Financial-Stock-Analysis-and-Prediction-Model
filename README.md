# Financial Stock Analysis and Prediction Model

Gerçek borsa verilerini çekerek teknik analiz yapan ve lineer regresyon ile gelecek fiyat tahmini sunan Python tabanlı bir finansal analiz aracı.

---

## Özellikler

- **Otomatik Veri İndirme** — `yfinance` ile gerçek zamanlı hisse senedi verisi çekme
- **İstatistiksel Analiz** — Ortalama getiri, volatilite ve korelasyon matrisi hesaplama
- **Teknik İndikatörler** — 5 ve 20 günlük hareketli ortalama (MA) ve 14 günlük RSI
- **Fiyat Tahmin Modeli** — Lineer regresyon ile gelecek fiyat projeksiyonu
- **Görselleştirme** — Kapanış fiyatları, günlük getiriler, teknik indikatörler ve tahmin grafikleri

---

## Teknolojiler

| Teknoloji | Kullanım Amacı |
|-----------|----------------|
| Python | Ana programlama dili |
| yfinance | Borsa verisi indirme |
| Pandas | Veri işleme |
| NumPy | Sayısal hesaplama |
| Matplotlib / Seaborn | Görselleştirme |
| scikit-learn | Lineer regresyon modeli |

---

## Kurulum

### Gereksinimler

- Python 3.8+

### Adım 1 — Repoyu klonla

```bash
git clone https://github.com/TahirAytekin/Financial-Stock-Analysis-and-Prediction-Model.git
cd Financial-Stock-Analysis-and-Prediction-Model
```

### Adım 2 — Bağımlılıkları yükle

```bash
pip install yfinance pandas numpy matplotlib seaborn scikit-learn
```

### Adım 3 — Analizi çalıştır

```bash
python Financial-Prediction.py
```

---

## Nasıl Çalışır?

```
1. yfinance → Hisse senedi verisi indir
2. Pandas   → Veriyi işle, getiri hesapla
3. MA / RSI → Teknik indikatörleri hesapla
4. scikit-learn → Lineer regresyon modeli eğit
5. Matplotlib → Grafikleri oluştur ve göster
```

### Örnek Çıktılar

- Kapanış fiyatı ve hareketli ortalama grafiği
- Günlük getiri dağılımı
- RSI indikatörü
- Lineer regresyon tahmin çizgisi ile birlikte gerçek fiyatlar

---

## Proje Yapısı

```
Financial-Stock-Analysis-and-Prediction-Model/
├── Financial-Prediction.py   # Ana analiz ve tahmin scripti
└── hisse_verisi.csv          # Örnek hisse senedi verisi
```

---

## Lisans

MIT License
