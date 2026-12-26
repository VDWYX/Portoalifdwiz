# Portofolio Alif Dwi - Mindsetcreativee

## Menjalankan
    python -m venv .venv
    .venv\Scripts\activate          # Windows
    source .venv/bin/activate       # Linux / macOS
    pip install -r requirements.txt
    python app.py                   # buka http://127.0.0.1:5000

Mode debug (hanya di laptop): set variabel FLASK_DEBUG=1.
Variabel SECRET_KEY wajib diisi saat online. API_KEY dibutuhkan untuk POST/PUT/DELETE.

## Upload ke GitHub
    git init
    git add .
    git commit -m "Portofolio Flask"
    git branch -M main
    git remote add origin git@github.com:USERNAME/portofolio-alif.git
    git push -u origin main

## Catatan
- Isi situs ada di data.py. Level skill dan tulisan blog masih draf.
- Pesan formulir tersimpan di pesan.db. Di Vercel penyimpanan ini sementara.

## Tes API
Buka /api/karya di browser, atau pakai Postman / Thunder Client.
