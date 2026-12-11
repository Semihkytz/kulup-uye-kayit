import os
import sys

from PySide6.QtCore import QFile
from PySide6.QtGui import QAction
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QSpinBox,
    QStatusBar,
    QTextEdit,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

# form.ui, main.py ile aynı klasörde durur
KLASOR = os.path.dirname(os.path.abspath(__file__))
UI_DOSYASI = os.path.join(KLASOR, "form.ui")
# Kayıtların saklandığı varsayılan dosya; uygulama açılırken buradan geri yüklenir
VARSAYILAN_DOSYA = os.path.join(KLASOR, "uyeler.txt")
ALAN_SAYISI = 7


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.kayitlar = []
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Öğrenci Kulübü Üye Kayıt Sistemi")
        self.resize(520, 700)
        self.arayuzu_yukle()
        self.formu_kur()
        self.menuleri_kur()
        self.sinyalleri_bagla()
        self.acilista_yukle()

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

    def menuleri_kur(self):
        # Aksiyonlar: aynı QAction hem menüye hem araç çubuğuna eklenir
        self.act_ac = QAction("Dosyadan Aç...", self)
        self.act_ac.setShortcut("Ctrl+O")
        self.act_ac.triggered.connect(self.dosyadan_ac)

        self.act_kaydet = QAction("Dosyaya Kaydet...", self)
        self.act_kaydet.setShortcut("Ctrl+S")
        self.act_kaydet.triggered.connect(self.dosyaya_kaydet)

        self.act_temizle = QAction("Formu Temizle", self)
        self.act_temizle.triggered.connect(self.temizle)

        self.act_cikis = QAction("Çıkış", self)
        self.act_cikis.setShortcut("Ctrl+Q")
        self.act_cikis.triggered.connect(self.close)

        self.act_hakkinda = QAction("Hakkında", self)
        self.act_hakkinda.triggered.connect(self.hakkinda)

        # Menü çubuğu
        menu_cubugu = self.menuBar()
        menu_dosya = menu_cubugu.addMenu("Dosya")
        menu_dosya.addAction(self.act_ac)
        menu_dosya.addAction(self.act_kaydet)
        menu_dosya.addSeparator()
        menu_dosya.addAction(self.act_cikis)

        menu_yardim = menu_cubugu.addMenu("Yardım")
        menu_yardim.addAction(self.act_hakkinda)

        # Araç çubuğu
        arac_cubugu = QToolBar("Araç Çubuğu")
        self.addToolBar(arac_cubugu)
        arac_cubugu.addAction(self.act_ac)
        arac_cubugu.addAction(self.act_kaydet)
        arac_cubugu.addAction(self.act_temizle)

        # Durum çubuğu
        self.durum_cubugu = QStatusBar()
        self.setStatusBar(self.durum_cubugu)
        self.durum_cubugu.showMessage("Hazır.")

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

        # Doğrulanan kaydı listeye ekle ve görünümü güncelle.
        # Dosyada alanlar | ile ayrıldığı için metinlerdeki | ve satır sonları temizlenir.
        kayit = [
            ad_soyad.replace("|", "/"),
            eposta.replace("|", "/"),
            bolum,
            str(sinif),
            uyelik,
            izin,
            notlar.replace("\n", " ").replace("|", "/"),
        ]
        self.kayitlar.append(kayit)
        self.kayitlari_goster()
        self.durum_cubugu.showMessage(f"Kayıt eklendi: {ad_soyad} (toplam {len(self.kayitlar)} kayıt)")

    def kayitlari_goster(self):
        # Her kaydı numaralı, okunur tek bir satır olarak yaz
        satirlar = []
        numara = 1
        for kayit in self.kayitlar:
            ad_soyad, eposta, bolum, sinif, uyelik, izin, notlar = kayit
            satirlar.append(f"{numara}) {ad_soyad} — {bolum} — {sinif}. sınıf — {uyelik} — {eposta}")
            numara += 1
        if self.txt_kayitlar is not None:
            self.txt_kayitlar.setPlainText("\n".join(satirlar))

    def temizle(self):
        self.txt_ad_soyad.clear()
        self.txt_eposta.clear()
        self.cmb_bolum.setCurrentIndex(0)
        self.spn_sinif.setValue(1)
        self.rad_aktif.setChecked(True)
        self.chk_iletisim.setChecked(False)
        self.txt_notlar.clear()
        self.lbl_durum.setText("Form temizlendi.")
        self.durum_cubugu.showMessage("Form temizlendi.")
        self.txt_ad_soyad.setFocus()

    def dosyaya_kaydet(self):
        if len(self.kayitlar) == 0:
            self.durum_cubugu.showMessage("Kaydedilecek kayıt yok.")
            return

        yol, _ = QFileDialog.getSaveFileName(
            self, "Kayıtları Kaydet", VARSAYILAN_DOSYA, "Metin Dosyaları (*.txt)"
        )
        # Kullanıcı diyaloğu iptal ettiyse yol boş gelir; sessizce çık
        if yol == "":
            return

        try:
            with open(yol, "w", encoding="utf-8") as dosya:
                for kayit in self.kayitlar:
                    dosya.write(" | ".join(kayit) + "\n")
        except OSError as hata:
            QMessageBox.critical(self, "Kaydetme hatası", f"Dosya yazılamadı:\n{hata}")
            self.durum_cubugu.showMessage("Kaydetme başarısız.")
            return

        self.durum_cubugu.showMessage(f"{len(self.kayitlar)} kayıt kaydedildi: {yol}")

    def dosyadan_ac(self):
        yol, _ = QFileDialog.getOpenFileName(
            self, "Kayıt Dosyası Aç", "", "Metin Dosyaları (*.txt)"
        )
        if yol == "":
            return

        self.dosyayi_yukle(yol)

    def acilista_yukle(self):
        # Daha önce kaydedilmiş dosya varsa kayıtları geri yükle
        if os.path.exists(VARSAYILAN_DOSYA):
            self.dosyayi_yukle(VARSAYILAN_DOSYA)
        else:
            self.durum_cubugu.showMessage("Kayıt dosyası yok, boş listeyle başlandı.")

    def dosyayi_yukle(self, yol):
        try:
            with open(yol, "r", encoding="utf-8") as dosya:
                satirlar = dosya.read().splitlines()
        except (OSError, UnicodeDecodeError) as hata:
            QMessageBox.critical(self, "Açma hatası", f"Dosya okunamadı:\n{hata}")
            self.durum_cubugu.showMessage("Dosya açılamadı; mevcut kayıtlar korundu.")
            return

        # Her satır 7 alandan oluşmalı; uymayan (bozuk) satırlar atlanır
        yeni_kayitlar = []
        bozuk = 0
        for satir in satirlar:
            if satir.strip() == "":
                continue
            kayit = []
            for parca in satir.split("|"):
                kayit.append(parca.strip())
            if len(kayit) == ALAN_SAYISI:
                yeni_kayitlar.append(kayit)
            else:
                bozuk += 1

        self.kayitlar = yeni_kayitlar
        self.kayitlari_goster()
        if bozuk > 0:
            QMessageBox.warning(
                self,
                "Bozuk satırlar",
                f"{bozuk} satır beklenen biçimde değildi ve atlandı.\n"
                f"{len(self.kayitlar)} kayıt yüklendi.",
            )
        self.durum_cubugu.showMessage(f"{len(self.kayitlar)} kayıt yüklendi: {yol}")

    def hakkinda(self):
        QMessageBox.information(
            self,
            "Hakkında",
            "Öğrenci Kulübü Üye Kayıt Sistemi\nGörsel Programlama ara sınav projesi",
        )


def main():
    app = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
