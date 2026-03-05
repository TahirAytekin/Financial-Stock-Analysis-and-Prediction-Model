
# Gerekli kütüphaneleri yükle
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# 1. VERİ OLUŞTUR & CSV'YE KAYDET
data = {
    'Tarih': pd.date_range(start='2023-01-01', periods=10, freq='D'),
    'Kapanis': [100, 102, 101, 103, 105, 104, 106, 108, 107, 110]
}
df = pd.DataFrame(data)
df.to_csv("hisse_verisi.csv", index=False)
print("CSV dosyası oluşturuldu.\n")

#  2. CSV DOSYASINI OKU
df = pd.read_csv("hisse_verisi.csv")

#  3. GETİRİ HESAPLA
df['Getiri'] = df['Kapanis'].pct_change() * 100

#  4. GÜN SÜTUNU EKLE (modelleme için)
df['Gun'] = range(len(df))

#  5. VERİ ÖZETİ
print("📌 İlk 5 Satır:\n", df.head(), "\n")
print("📌 İstatistiksel Özet:\n", df.describe(), "\n")
print("📌 Ortalama Getiri: ", df['Getiri'].mean())
print("📌 Volatilite (Std): ", df['Getiri'].std(), "\n")

#  6. GRAFİKLER
# Kapanış Fiyatları
plt.figure(figsize=(10, 4))
plt.plot(df['Tarih'], df['Kapanis'], marker='o')
plt.title("Hisse Kapanış Fiyatları")
plt.xlabel("Tarih")
plt.ylabel("Fiyat")
plt.grid(True)
plt.show()

# Getiri Grafiği
plt.figure(figsize=(10, 4))
plt.bar(df['Tarih'], df['Getiri'], color='orange')
plt.title("Günlük Getiriler (%)")
plt.xlabel("Tarih")
plt.ylabel("Getiri (%)")
plt.grid(True)
plt.show()

# Korelasyon Matrisi
plt.figure(figsize=(6, 4))
sns.heatmap(df.drop('Tarih', axis=1).corr(), annot=True, cmap='coolwarm')
plt.title("Korelasyon Matrisi")
plt.show()

# 7. REGRESYON MODELİ (Gun -> Kapanış)
X = df[['Gun']]
y = df['Kapanis']

# Eğitim ve test bölmesi
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Model kur ve eğit
model = LinearRegression()
model.fit(X_train, y_train)

# Tahmin yap
y_pred = model.predict(X_test)

# Tahmin vs Gerçek Grafiği
plt.figure(figsize=(10, 5))
plt.scatter(X_test, y_test, color='blue', label='Gerçek Fiyatlar')
plt.plot(X_test, y_pred, color='red', linewidth=2, label='Tahmin Edilen Fiyatlar')
plt.title("Gerçek vs Tahmin Edilen Kapanış Fiyatları")
plt.xlabel("Gün")
plt.ylabel("Kapanış Fiyatı")
plt.legend()
plt.grid(True)
plt.show()

# MSE Hesapla
mse = mean_squared_error(y_test, y_pred)
print(" Mean Squared Error (Hata Oranı):", mse)


import yfinance as yf
import pandas as pd

# ASELS hissesini 2023 boyunca indir
asels = yf.download("ASELS.IS", start="2020-01-01", end="2024-01-01")

# Sadece kapanış fiyatları ve hacimle çalış
df = asels[['Close', 'Volume']].copy()
df.rename(columns={'Close': 'Kapanis', 'Volume': 'Hacim'}, inplace=True)

# Günlük getiri ekle
df['Getiri'] = df['Kapanis'].pct_change() * 100

print(df.head())

df['MA_5'] = df['Kapanis'].rolling(window=5).mean()
df['MA_20'] = df['Kapanis'].rolling(window=20).mean()

def rsi(data, window=14):
    delta = data.diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)
    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

df['RSI_14'] = rsi(df['Kapanis'])

plt.figure(figsize=(12,6))
plt.plot(df['Kapanis'], label='Kapanış', linewidth=2)
plt.plot(df['MA_5'].dropna(), label='5 Günlük MA', linestyle='--')
plt.plot(df['MA_20'].dropna(), label='20 Günlük MA', linestyle='--')
plt.title('ASELS Kapanış ve Hareketli Ortalamalar')
plt.legend()
plt.grid()
plt.show()

plt.figure(figsize=(10,3))
plt.plot(df['RSI_14'], color='purple')
plt.axhline(70, color='red', linestyle='--')
plt.axhline(30, color='green', linestyle='--')
plt.title('RSI (14 Günlük)')
plt.grid()
plt.show()

# Gerekli kütüphaneler
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Veriyi oku
df = pd.read_csv("hisse_verisi.csv")

# Tarih sütununu datetime tipine çevir
df["Tarih"] = pd.to_datetime(df["Tarih"])

# Gün sayısı sütunu ekle (modelde kullanılacak)
df["Gun"] = (df["Tarih"] - df["Tarih"].min()).dt.days

# Model için veri hazırlığı
X = df[["Gun"]]  # Bağımsız değişken: gün sayısı
y = df["Kapanis"]  # Bağımlı değişken: kapanış fiyatı

# Lineer Regresyon modeli kur
model = LinearRegression()
model.fit(X, y)

# 2026-01-01 tarihinin kaçıncı gün olduğunu hesapla
hedef_tarih = pd.to_datetime("2026-01-01")
gun_sayisi = (hedef_tarih - df["Tarih"].min()).days
print(" Tahmin edilecek gün:", gun_sayisi)

# 2026 için tahmin
tahmin = model.predict([[gun_sayisi]])
print(f" ASELSAN 2026 Ocak tahmini fiyatı: {round(tahmin[0], 2)} TL")

# Görselleştirme
plt.figure(figsize=(10, 5))
plt.plot(df["Tarih"], df["Kapanis"], label="Gerçek Fiyatlar")
plt.plot(df["Tarih"], model.predict(X), label="Trend Çizgisi (Regresyon)", linestyle="--")
plt.axvline(hedef_tarih, color="red", linestyle=":", label="2026 Tahmini Noktası")
plt.scatter(hedef_tarih, tahmin, color="red", label=f"Tahmin: {round(tahmin[0], 2)} TL")
plt.title("ASELSAN 2026 Fiyat Tahmini (Lineer Model)")
plt.xlabel("Tarih")
plt.ylabel("Kapanış Fiyatı (TL)")
plt.legend()
plt.grid(True)
plt.show()

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression

# Örnek veri okuma (kendi verinle değiştir)
df = pd.read_csv("hisse_verisi.csv")
df["Tarih"] = pd.to_datetime(df["Tarih"])
df["Gun"] = (df["Tarih"] - df["Tarih"].min()).dt.days

# Model kurma
X = df[["Gun"]]
y = df["Kapanis"]
model = LinearRegression()
model.fit(X, y)

# Regresyon tahmini (tüm günler için)
df["Trend"] = model.predict(X)

# Grafik çizimi
plt.figure(figsize=(12,6))

# 1. Geçmiş kapanış fiyatları çizgi grafiği
plt.plot(df["Tarih"], df["Kapanis"], label="Gerçek Fiyatlar", color="blue", linewidth=2)

# 2. Regresyon trend çizgisi (lineer tahmin)
plt.plot(df["Tarih"], df["Trend"], label="Trend Çizgisi (Regresyon)", color="orange", linestyle="--")

# 3. 2026 tahmini noktasını göster (grafikte son tarih sonrası)
hedef_tarih = pd.to_datetime("2023-01-01")
gun_sayisi = (hedef_tarih - df["Tarih"].min()).days
tahmin = model.predict([[gun_sayisi]])

plt.scatter(hedef_tarih, tahmin, color="red", label=f"2026 Tahmini: {round(tahmin[0],2)} TL", zorder=5)
plt.axvline(hedef_tarih, color="red", linestyle=":", alpha=0.5)

plt.title("ASELSAN 2026 Fiyat Tahmini (Lineer Model)")
plt.xlabel("Tarih")
plt.ylabel("Kapanış Fiyatı (TL)")
plt.legend()
plt.grid(True)
plt.show()



