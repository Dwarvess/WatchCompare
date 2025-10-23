# WatchCompare (Saat Karşılaştırma Sitesi)

Bu proje, Python, Flask ve SQLite kullanılarak oluşturulmuş basit bir saat teknik özellik karşılaştırma sitesidir. 

Kullanıcıların bir saat veritabanında arama yapmasına ve seçtikleri birden fazla saatin teknik özelliklerini (kasa çapı, mekanizma vb.) yan yana bir tabloda karşılaştırmasına olanak tanır.

## Özellikler

* **Dinamik Veritabanı:** Veritabanı, uygulama çalıştırılmadan önce `data.json` dosyasından otomatik olarak oluşturulur.
* **Veri Kaynağı:** Yeni saat eklemek için sadece `data.json` dosyasını düzenlemek yeterlidir.
* **Arama:** Marka veya modele göre arama çubuğu.
* **Karşılaştırma:** 2 veya daha fazla saati seçip teknik özelliklerini bir tabloda karşılaştırma.

## Kullanılan Teknolojiler

* **Backend:** Python 3, Flask
* **Frontend:** HTML, CSS (Jinja2 şablonlama motoru ile)
* **Veritabanı:** SQLite

## Görseller Hakkında

Bu projedeki `data.json` dosyası, `static/images/` klasöründe yerel resim dosyaları (`.jpg`, `.png` vb.) olduğunu varsayacak şekilde ayarlanmıştır. Projeyi klonladıktan sonra bu klasörü (`static/images/`) oluşturup, `data.json`'da belirttiğiniz adlarla (`seiko_srpd55k1.jpg` gibi) kendi görsellerinizi eklemeniz gerekmektedir.

## Kurulum ve Çalıştırma

Bu projeyi kendi bilgisayarınızda çalıştırmak için:

1.  Bu depoyu (repository) klonlayın:
    ```bash
    git clone [https://github.com/](https://github.com/)Dwarvess/WatchCompare.git
    cd WatchCompare
    ```

2.  Bir sanal ortam (virtual environment) oluşturun ve aktifleştirin:
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

3.  Gerekli kütüphaneleri `requirements.txt` dosyasından yükleyin:
    ```bash
    pip install -r requirements.txt
    ```

4.  Veritabanını `data.json` dosyasından oluşturmak için `database_setup.py` script'ini çalıştırın:
    ```bash
    python database_setup.py
    ```

5.  Flask sunucusunu başlatın:
    ```bash
    flask --app app run --debug
    ```

6.  Tarayıcınızda `http://127.0.0.1:5000/` adresine gidin.