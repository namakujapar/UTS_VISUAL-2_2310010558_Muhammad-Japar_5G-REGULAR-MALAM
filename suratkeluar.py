from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crudsuratkeluar import crudsuratkeluar

class suratkeluar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # === Load UI ===
        file_ui = QFile("formsuratkeluar.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file_ui, self)
        file_ui.close()

        # CRUD
        self.db = crudsuratkeluar()

        # Ambil objek UI
        self.txtNoKantor = self.ui.nomorSuratKantorLineEdit
        self.txtTanggal = self.ui.tanggalKeluarDateEdit
        self.txtTujuan = self.ui.tujuanSuratLineEdit
        self.tbl = self.ui.tableWidget

        # Tombol
        self.ui.pushButton.clicked.connect(self.simpan)      # Simpan
        self.ui.pushButton_2.clicked.connect(self.hapus)     # Hapus
        self.ui.pushButton_3.clicked.connect(self.ubah)      # Edit

        # Tabel diklik → pindah ke input
        self.tbl.cellClicked.connect(self.tampilKeInput)

        # Tampilkan isi tabel
        self.tampilData()

        self.show()

    # =================================================================
    def tampilData(self):
        data = self.db.tampilSuratKeluar()
        self.tbl.setRowCount(len(data))
        self.tbl.setColumnCount(3)

        self.tbl.setHorizontalHeaderLabels([
            "Nomor Surat Kantor", "Tanggal Keluar", "Tujuan Surat"
        ])

        for r, row in enumerate(data):
            for c, val in enumerate(row):
                self.tbl.setItem(r, c, QTableWidgetItem(str(val)))

        self.tbl.resizeColumnsToContents()

    # =================================================================
    def tampilKeInput(self, row, col):
        self.txtNoKantor.setText(self.tbl.item(row, 0).text())
        self.txtTanggal.setDate(
            self.txtTanggal.date().fromString(self.tbl.item(row, 1).text(), "yyyy-MM-dd")
        )
        self.txtTujuan.setText(self.tbl.item(row, 2).text())

    # =================================================================
    def simpan(self):
        self.db.simpanSuratKeluar(
            self.txtNoKantor.text(),
            self.txtTanggal.text(),
            self.txtTujuan.text(),
        )
        QMessageBox.information(self, "Berhasil", "Surat keluar disimpan!")
        self.tampilData()
        self.kosongkan()

    # =================================================================
    def ubah(self):
        self.db.ubahSuratKeluar(
            self.txtNoKantor.text(),
            self.txtTanggal.text(),
            self.txtTujuan.text(),
        )
        QMessageBox.information(self, "Berhasil", "Data surat keluar diubah!")
        self.tampilData()
        self.kosongkan()

    # =================================================================
    def hapus(self):
        self.db.hapusSuratKeluar(self.txtNoKantor.text())
        QMessageBox.information(self, "Berhasil", "Data surat keluar dihapus!")
        self.tampilData()
        self.kosongkan()

    # =================================================================
    def kosongkan(self):
        self.txtNoKantor.clear()
        self.txtTujuan.clear()
        self.txtTanggal.setDate(self.txtTanggal.minimumDate())
