import sys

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


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Öğrenci Kulübü Üye Kayıt Sistemi")
        self.resize(500, 450)

        merkez = QWidget()
        self.setCentralWidget(merkez)

        # Ana dikey düzen: başlık, form, butonlar
        ana_duzen = QVBoxLayout()
        merkez.setLayout(ana_duzen)

        self.lbl_baslik = QLabel("Kulüp Üye Kaydı")
        ana_duzen.addWidget(self.lbl_baslik)

        # Form alanları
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

        # Solda etiket, sağda giriş alanı
        form = QFormLayout()
        form.addRow("Ad soyad:", self.txt_ad_soyad)
        form.addRow("E-posta:", self.txt_eposta)
        form.addRow("Bölüm:", self.cmb_bolum)
        form.addRow("Sınıf:", self.spn_sinif)
        form.addRow("Üyelik türü:", uyelik_duzeni)
        form.addRow("İletişim izni:", self.chk_iletisim)
        form.addRow("Notlar:", self.txt_notlar)
        ana_duzen.addLayout(form)

        # Butonlar yatay düzende, ana dikey düzenin içinde
        self.btn_kaydet = QPushButton("Kaydet")
        self.btn_temizle = QPushButton("Temizle")
        buton_duzeni = QHBoxLayout()
        buton_duzeni.addWidget(self.btn_kaydet)
        buton_duzeni.addWidget(self.btn_temizle)
        ana_duzen.addLayout(buton_duzeni)

        # Boş alan alta itilir, form üstte toplu durur
        ana_duzen.addStretch()


def main():
    app = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
