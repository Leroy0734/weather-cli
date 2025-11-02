# Komut Satırı (CLI) Hava Durumu Uygulaması

Bu proje, Python kullanarak komut satırından hava durumu bilgisi sorgulamayı sağlayan basit bir araçtır. OpenWeatherMap API'sini kullanarak anlık hava durumu verilerini çeker.

## 🚀 Özellikler
* Belirtilen şehrin anlık sıcaklık, hissedilen sıcaklık ve hava durumunu (örn: "Parçalı bulutlu") gösterir.
* Sıcaklıkları Celcius (°C) cinsinden alır.
* Hava durumu açıklamalarını Türkçe olarak sağlar.
* Geçersiz şehir adları veya API anahtarı hataları için temel hata yönetimi yapar.

## 🛠️ Kullanılan Teknolojiler
* **Python 3**
* **OpenWeatherMap API**
* **requests**
* **sys**

## ⚙️ Kurulum ve Kullanım

1.  **Projeyi klonlayın veya indirin:**
    (GitHub'daki `Code` butonundan ZIP olarak indirebilir veya `git clone` kullanabilirsiniz.)

2.  **Gerekli kütüphaneyi yükleyin:**
    ```bash
    pip install requests
    ```

## 💻 Çalıştırma

Programı terminal veya komut istemcisinden iki şekilde çalıştırabilirsiniz:

**1. Komut satırı argümanı ile:**
```bash
python weather.py Istanbul
```

```bash
python weather.py "New York"
```

**2. Argümansız (program sizden şehir adı ister):**
```bash
python weather.py
```

**Örnek Çıktı:**
```
Hava durumunu öğrenmek istediğiniz şehri girin: Londra

Londra İçin Hava Durumu:
-----------------------------------
Durum:     Hafif yağmurlu
Sıcaklık:  12.4°C
Hissedilen: 11.9°C
```
