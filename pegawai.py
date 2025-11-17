from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crudpegawai import crudpegawai

class pegawai(QWidget):
    def __init__(self, parent=None):     # ← WAJIB pakai __init__
        super().__init__(parent)

        # === Load UI ===
        file_ui = QFile("formpegawai.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file_ui, self)
        file_ui.close()

        self.db = crudpegawai()

        # Ambil objek UI
        self.txtID = self.ui.iDPegawaiLineEdit
        self.txtNama = self.ui.namaLengkapLineEdit
        self.cbJabatan = self.ui.jabatanComboBox
        self.tbl = self.ui.tableWidget

        # Tombol
        self.ui.simpanButton.clicked.connect(self.simpan)
        self.ui.ubahButton.clicked.connect(self.ubah)
        self.ui.hapusButton.clicked.connect(self.hapus)

        # Click tabel
        self.tbl.cellClicked.connect(self.tampilKeInput)

        self.tampilData()
        self.show()   # supaya tampil

    def tampilData(self):
        data = self.db.tampilPegawai()
        self.tbl.setRowCount(len(data))
        self.tbl.setColumnCount(3)
        self.tbl.setHorizontalHeaderLabels(["ID Pegawai", "Nama Lengkap", "Jabatan"])

        for r, row in enumerate(data):
            for c, val in enumerate(row):
                self.tbl.setItem(r, c, QTableWidgetItem(str(val)))

        self.tbl.resizeColumnsToContents()

    def tampilKeInput(self, row, column):
        self.txtID.setText(self.tbl.item(row, 0).text())
        self.txtNama.setText(self.tbl.item(row, 1).text())
        self.cbJabatan.setCurrentText(self.tbl.item(row, 2).text())

    def simpan(self):
        self.db.simpanPegawai(self.txtID.text(), self.txtNama.text(), self.cbJabatan.currentText())
        QMessageBox.information(self, "Berhasil", "Data pegawai tersimpan!")
        self.tampilData()
        self.kosongkan()

    def ubah(self):
        self.db.ubahPegawai(self.txtID.text(), self.txtNama.text(), self.cbJabatan.currentText())
        QMessageBox.information(self, "Berhasil", "Data berhasil diubah!")
        self.tampilData()
        self.kosongkan()

    def hapus(self):
        self.db.hapusPegawai(self.txtID.text())
        QMessageBox.information(self, "Berhasil", "Data berhasil dihapus!")
        self.tampilData()
        self.kosongkan()

    def kosongkan(self):
        self.txtID.clear()
        self.txtNama.clear()
        self.cbJabatan.setCurrentIndex(0)
