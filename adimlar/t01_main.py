import sys

from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Öğrenci Kulübü Üye Kayıt Sistemi")
        self.resize(500, 400)

        merkez = QWidget()
        self.setCentralWidget(merkez)

        self.lbl_baslik = QLabel("Kulüp Üye Kaydı")
        self.txt_ad_soyad = QLineEdit()
        self.txt_ad_soyad.setPlaceholderText("Ad Soyad")
        self.btn_kaydet = QPushButton("Kaydet")

        duzen = QVBoxLayout()
        duzen.addWidget(self.lbl_baslik)
        duzen.addWidget(self.txt_ad_soyad)
        duzen.addWidget(self.btn_kaydet)
        merkez.setLayout(duzen)


def main():
    app = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
