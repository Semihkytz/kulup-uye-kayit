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
    QMessageBox,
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
        self.sinyalleri_bagla()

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

        # Kullanıcıya canlı geri bildirim verilen etiket
        self.lbl_durum = QLabel("Formu doldurup Kaydet'e basınız.")
        ana_duzen.addWidget(self.lbl_durum)

        ana_duzen.addStretch()

        if self.wdg_form is not None:
            self.wdg_form.setLayout(ana_duzen)
        else:
            print("Uyarı: wdg_form bulunamadı, form.ui dosyasını kontrol edin.")

    def sinyalleri_bagla(self):
        # Fonksiyon adları parantezsiz verilir; sinyal geldiğinde Qt çağırır
        self.btn_kaydet.clicked.connect(self.kaydet)
        self.btn_temizle.clicked.connect(self.temizle)
        self.txt_eposta.textChanged.connect(self.eposta_degisti)
        self.txt_ad_soyad.returnPressed.connect(self.kaydet)
        self.txt_eposta.returnPressed.connect(self.kaydet)

    def eposta_degisti(self, metin):
        # Kullanıcı yazarken e-postanın geçerli görünüp görünmediğini bildir
        if metin == "":
            self.lbl_durum.setText("Formu doldurup Kaydet'e basınız.")
        elif "@" in metin:
            self.lbl_durum.setText("E-posta uygun görünüyor.")
        else:
            self.lbl_durum.setText("E-posta adresi @ işareti içermelidir.")

    def kaydet(self):
        ad_soyad = self.txt_ad_soyad.text().strip()
        eposta = self.txt_eposta.text().strip()

        # Doğrulama: hata varsa uyar ve işlemi durdur
        if ad_soyad == "":
            QMessageBox.warning(self, "Eksik bilgi", "Ad soyad alanı boş bırakılamaz.")
            self.txt_ad_soyad.setFocus()
            return
        if "@" not in eposta:
            QMessageBox.warning(
                self,
                "Geçersiz e-posta",
                "E-posta adresi @ işareti içermelidir.\nÖrnek: ad@universite.edu.tr",
            )
            self.txt_eposta.setFocus()
            return

        bolum = self.cmb_bolum.currentText()
        sinif = self.spn_sinif.value()
        if self.rad_aktif.isChecked():
            uyelik = "Aktif üye"
        else:
            uyelik = "Fahri üye"
        if self.chk_iletisim.isChecked():
            izin = "Evet"
        else:
            izin = "Hayır"
        notlar = self.txt_notlar.toPlainText().strip()

        ozet = (
            "Üye kaydı alındı.\n\n"
            f"Ad soyad: {ad_soyad}\n"
            f"E-posta: {eposta}\n"
            f"Bölüm: {bolum}\n"
            f"Sınıf: {sinif}\n"
            f"Üyelik türü: {uyelik}\n"
            f"İletişim izni: {izin}\n"
            f"Notlar: {notlar}"
        )
        QMessageBox.information(self, "Kayıt başarılı", ozet)
        self.lbl_durum.setText(f"Son kayıt: {ad_soyad}")

    def temizle(self):
        self.txt_ad_soyad.clear()
        self.txt_eposta.clear()
        self.cmb_bolum.setCurrentIndex(0)
        self.spn_sinif.setValue(1)
        self.rad_aktif.setChecked(True)
        self.chk_iletisim.setChecked(False)
        self.txt_notlar.clear()
        self.lbl_durum.setText("Form temizlendi.")
        self.txt_ad_soyad.setFocus()


def main():
    app = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
