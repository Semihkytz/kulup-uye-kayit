# 📋 Kulüp Üye Kayıt Uygulaması

Python ve **PySide6 (Qt)** ile yazılmış masaüstü üye kayıt uygulaması. Görsel Programlama dersi ara projesi.

![Ekran görüntüsü](ekran-goruntuleri/e01.png)

## Özellikler
- Qt Designer ile tasarlanmış arayüz (`form.ui`), `QUiLoader` ile çalışma anında yüklenir
- Form doğrulama, kayıt ekleme / listeleme
- Kayıtları dosyaya kaydetme ve açılışta geri yükleme
- Menü, araç çubuğu ve durum çubuğu

## Çalıştırma
```bash
python -m venv venv
venv\Scripts\activate
pip install PySide6
python main.py
```

`adimlar/` klasörü projenin adım adım gelişimini (t01 → t06) gösterir. `uyeler.txt` örnek (sahte) verilerdir.
