import os
import sys

from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QRadioButton,
    QSpinBox,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

# form.ui, main.py ile aynı klasörde durur
UI_DOSYASI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "form.ui")


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Öğrenci Kulübü Üye Kayıt Sistemi")
        self.resize(520, 640)
        self.arayuzu_yukle()
        self.formu_kur()

    def arayuzu_yukle(self):
        # Qt Designer'da hazırlanan tasarımı çalışma anında yükle
        dosya = QFile(UI_DOSYASI)
        dosya.open(QFile.ReadOnly)
        yukleyici = QUiLoader()
        self.ui = yukleyici.load(dosya)
        dosya.close()
        self.setCentralWidget(self.ui)

        # Bileşenlere objectName üzerinden eriş
        self.lbl_baslik = self.ui.findChild(QLabel, "lbl_baslik")
        self.wdg_form = self.ui.findChild(QWidget, "wdg_form")
        self.txt_kayitlar = self.ui.findChild(QTextEdit, "txt_kayitlar")

        # İsim yanlışsa findChild None döner; kullanmadan önce kontrol et
        if self.lbl_baslik is not None:
            self.lbl_baslik.setText("Kulüp Üye Kaydı — Yeni Üye Formu")
        else:
            print("Uyarı: lbl_baslik bulunamadı, form.ui dosyasını kontrol edin.")

        if self.txt_kayitlar is not None:
            self.txt_kayitlar.setReadOnly(True)
            self.txt_kayitlar.setPlaceholderText("Henüz kayıt yok.")
        else:
            print("Uyarı: txt_kayitlar bulunamadı, form.ui dosyasını kontrol edin.")

    def formu_kur(self):
        # Veri giriş formu kodla kurulur ve tasarımdaki wdg_form alanına yerleştirilir
        ana_duzen = QVBoxLayout()

        self.txt_ad_soyad = QLineEdit()
        self.txt_ad_soyad.setPlaceholderText("Örn. Ayşe Yılmaz")

        self.txt_eposta = QLineEdit()
        self.txt_eposta.setPlaceholderText("ornek@universite.edu.tr")

        self.cmb_bolum = QComboBox()
        self.cmb_bolum.addItems([
            "Bilişim Sistemleri ve Teknolojisi",
            "Bilgisayar Mühendisliği",
            "Elektrik-Elektronik",
            "İşletme",
            "Diğer",
        ])

        self.spn_sinif = QSpinBox()
        self.spn_sinif.setRange(1, 4)

        self.rad_aktif = QRadioButton("Aktif üye")
        self.rad_fahri = QRadioButton("Fahri üye")
        self.rad_aktif.setChecked(True)
        uyelik_duzeni = QHBoxLayout()
        uyelik_duzeni.addWidget(self.rad_aktif)
        uyelik_duzeni.addWidget(self.rad_fahri)
        uyelik_duzeni.addStretch()

        self.chk_iletisim = QCheckBox("E-posta ile bilgilendirme almak istiyorum")

        self.txt_notlar = QTextEdit()
        self.txt_notlar.setFixedHeight(70)

        form = QFormLayout()
        form.addRow("Ad soyad:", self.txt_ad_soyad)
        form.addRow("E-posta:", self.txt_eposta)
        form.addRow("Bölüm:", self.cmb_bolum)
        form.addRow("Sınıf:", self.spn_sinif)
        form.addRow("Üyelik türü:", uyelik_duzeni)
        form.addRow("İletişim izni:", self.chk_iletisim)
        form.addRow("Notlar:", self.txt_notlar)
        ana_duzen.addLayout(form)

        self.btn_kaydet = QPushButton("Kaydet")
        self.btn_temizle = QPushButton("Temizle")
        buton_duzeni = QHBoxLayout()
        buton_duzeni.addWidget(self.btn_kaydet)
        buton_duzeni.addWidget(self.btn_temizle)
        ana_duzen.addLayout(buton_duzeni)

        ana_duzen.addStretch()

        if self.wdg_form is not None:
            self.wdg_form.setLayout(ana_duzen)
        else:
            print("Uyarı: wdg_form bulunamadı, form.ui dosyasını kontrol edin.")


def main():
    app = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
