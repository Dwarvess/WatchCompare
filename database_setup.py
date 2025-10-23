# database_setup.py (Yerel Resim Sürümü)

import sqlite3
import os
import json 

DB_NAME = "watches.db"
JSON_SOURCE = "data.json"

if os.path.exists(DB_NAME):
    os.remove(DB_NAME)
    print(f"Eski {DB_NAME} dosyası silindi.")

try:
    with open(JSON_SOURCE, 'r', encoding='utf-8') as f:
        watches_data = json.load(f)
    print(f"'{JSON_SOURCE}' dosyasından {len(watches_data)} adet saat verisi başarıyla okundu.")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Tabloyu 'image_file' olarak güncelledik
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS watches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        brand TEXT NOT NULL,
        model TEXT NOT NULL,
        model_code TEXT,
        mechanism TEXT,
        case_diameter_mm INTEGER,
        case_material TEXT,
        water_resistance_m INTEGER,
        glass_type TEXT,
        image_file TEXT 
    )
    ''')
    print("'watches' tablosu (Yerel Resim Sürümü) başarıyla oluşturuldu.")

    watches_to_insert = []
    for watch in watches_data:
        watches_to_insert.append((
            watch.get('brand'),
            watch.get('model'),
            watch.get('model_code'),
            watch.get('mechanism'),
            watch.get('case_diameter_mm'),
            watch.get('case_material'),
            watch.get('water_resistance_m'),
            watch.get('glass_type'),
            # 'image_url' yerine 'image_file' okuyoruz
            watch.get('image_file') 
        ))

    cursor.executemany("""
    INSERT INTO watches 
    (brand, model, model_code, mechanism, case_diameter_mm, case_material, water_resistance_m, glass_type, image_file) 
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, watches_to_insert)

    print(f"{len(watches_to_insert)} adet saat veritabanına başarıyla eklendi.")
    conn.commit()

except Exception as e:
    print(f"Bir hata oluştu: {e}")
finally:
    if 'conn' in locals() and conn:
        conn.close()
        print("Veritabanı bağlantısı kapatıldı.")