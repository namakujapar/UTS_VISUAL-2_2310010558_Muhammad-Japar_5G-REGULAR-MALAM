import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

from pegawai import pegawai
from suratmasuk import suratmasuk
from suratkeluar import suratkeluar
from disposisi import disposisi   # ← sudah benar, tanpa spasi di depan


class MainWindow:
    def __init__(self):
        # load UI sebagai QMainWindow langsung
        file = QFile("form.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.win = loader.load(file)
        file.close()

        # sambungkan menu
        self.win.actionPegawai.triggered.connect(self.bukaFormPegawai)
        self.win.actionSurat_Masuk.triggered.connect(self.bukaSuratMasuk)
        self.win.actionSurat_Keluar.triggered.connect(self.bukaSuratKeluar)
        self.win.actionDisposisi.triggered.connect(self.bukaDisposisi)

    def show(self):
        self.win.show()

    # Form lain
    def bukaFormPegawai(self):
        self.formPegawai = pegawai()
        self.formPegawai.show()

    def bukaSuratMasuk(self):
        self.formSuratMasuk = suratmasuk()
        self.formSuratMasuk.show()

    def bukaSuratKeluar(self):
        self.formSuratKeluar = suratkeluar()
        self.formSuratKeluar.show()

    def bukaDisposisi(self):
        self.formDisposisi = disposisi()
        self.formDisposisi.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
