# app.py

import sqlite3
# 'g', 'request' ve 'render_template' Flask'tan import edilmeli
from flask import Flask, render_template, request, g

# Flask uygulamasını başlat
app = Flask(__name__)

# Veritabanı dosyamızın adı
DATABASE = 'watches.db'

# ---- Veritabanı Bağlantı Fonksiyonları ----
# Bu fonksiyon, bir istek (request) başladığında veritabanına bağlanır.
def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        # Sonuçları tuple yerine sözlük (dictionary) gibi almamızı sağlar
        # Bu, HTML tarafında (watch.brand, watch.model) kullanmamızı sağlar
        db.row_factory = sqlite3.Row
    return db

# Bu fonksiyon, bir istek bittiğinde veritabanı bağlantısını otomatik kapatır.
@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

# ---- Sayfa Yönlendirmeleri (Routes) ----

# 1. Ana Sayfa (Adres: http://127.0.0.1:5000/)
# BU FONKSİYON ARAMA ÖZELLİĞİ İÇİN GÜNCELLENDİ
@app.route('/')
def index():
    # URL'den 'search_query' parametresini al (örn: /?search_query=Seiko)
    search_term = request.args.get('search_query', None)
    
    db = get_db()
    
    if search_term:
        # Eğer arama yapıldıysa:
        # Marka (brand) VEYA model (model) sütunlarında arama yap
        # % işareti "içinde geçiyorsa" anlamına gelir (SQL LIKE)
        query = "SELECT * FROM watches WHERE brand LIKE ? OR model LIKE ?"
        # Arama teriminin başına ve sonuna % ekliyoruz
        search_param = f"%{search_term}%"
        cursor = db.execute(query, (search_param, search_param))
    else:
        # Eğer arama yapılmadıysa (ana sayfa normal açıldıysa):
        # Tüm saatleri çek
        cursor = db.execute('SELECT * FROM watches')
    
    all_watches = cursor.fetchall()
    
    # 'index.html' şablonuna hem saat listesini hem de arama terimini gönder
    # 'search_term=search_term' ekledik
    return render_template('index.html', watches=all_watches, search_term=search_term)


# 2. Karşılaştırma Sayfası (Adres: http://127.0.0.1:5000/compare?compare_id=1&compare_id=3)
# (Bu fonksiyonda değişiklik yok)
@app.route('/compare')
def compare():
    # 1. Tarayıcının URL'sinden 'compare_id' listesini al
    # (örn: ['1', '3', '5'])
    selected_ids = request.args.getlist('compare_id')

    # 2. Python'da '?' ile sorgu oluşturmak için ID listesini hazırlayalım
    # ['1', '3'] listesini '?,?' string'ine dönüştürür
    placeholders = ','.join(['?'] * len(selected_ids))
    
    # 3. Veritabanından SADECE seçilen ID'lere sahip saatleri çek
    
    selected_watches = [] # Boş bir liste ile başlayalım
    
    # Eğer en az 1 ID seçildiyse sorguyu çalıştır
    if selected_ids:
        query = f"SELECT * FROM watches WHERE id IN ({placeholders})"
        db = get_db()
        cursor = db.execute(query, selected_ids)
        selected_watches = cursor.fetchall()

    # 4. 'compare.html' şablonuna bu saat listesini gönder
    return render_template('compare.html', watches=selected_watches)


# ---- Uygulamayı Çalıştırma ----
if __name__ == '__main__':
    # Debug=True: Hata ayıklama modunu açar. 
    # Kodda değişiklik yapınca sunucuyu yeniden başlatır.
    app.run(debug=True)