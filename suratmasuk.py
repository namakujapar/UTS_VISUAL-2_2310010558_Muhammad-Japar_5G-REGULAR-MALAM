from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crudsuratmasuk import crudsuratmasuk

class suratmasuk(QWidget):
    def __init__(self, parent=None):     # ← WAJIB pakai __init__
        super().__init__(parent)

        # === Load UI ===
        file_ui = QFile("formsuratmasuk.ui")
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file_ui, self)
        file_ui.close()

        # CRUD
        self.db = crudsuratmasuk()

        # Ambil objek UI
        self.txtAgenda = self.ui.nomorAgendaLineEdit
        self.txtNoSurat = self.ui.nomorSuratMasukLineEdit
        self.txtTanggal = self.ui.tanggalMasukDateEdit
        self.txtAsalSurat = self.ui.asalSuratLineEdit

        self.tbl = self.ui.tableWidgetsuratmasuk

        # Tombol
        self.ui.pushButton.clicked.connect(self.simpan)        # Simpan
        self.ui.pushButton_2.clicked.connect(self.hapus)       # Hapus
        self.ui.pushButton_3.clicked.connect(self.ubah)        # Ubah

        # Tabel diklik → pindah ke input
        self.tbl.cellClicked.connect(self.tampilKeInput)

        # Tampilkan isi tabel
        self.tampilData()

        self.show()   # supaya tampil

    # =================================================================
    def tampilData(self):
        data = self.db.tampilSuratMasuk()
        self.tbl.setRowCount(len(data))
        self.tbl.setColumnCount(4)
        self.tbl.setHorizontalHeaderLabels([
            "Nomor Agenda", "Nomor Surat Masuk", "Tanggal Masuk", "Asal Surat"
        ])

        for r, row in enumerate(data):
            for c, val in enumerate(row):
                self.tbl.setItem(r, c, QTableWidgetItem(str(val)))

        self.tbl.resizeColumnsToContents()

    # =================================================================
    def tampilKeInput(self, row, col):
        self.txtAgenda.setText(self.tbl.item(row, 0).text())
        self.txtNoSurat.setText(self.tbl.item(row, 1).text())
        self.txtTanggal.setDate(
            self.txtTanggal.date().fromString(self.tbl.item(row, 2).text(), "yyyy-MM-dd")
        )
        self.txtAsalSurat.setText(self.tbl.item(row, 3).text())

    # =================================================================
    def simpan(self):
        self.db.simpanSuratMasuk(
            self.txtAgenda.text(),
            self.txtNoSurat.text(),
            self.txtTanggal.text(),
            self.txtAsalSurat.text(),
        )
        QMessageBox.information(self, "Berhasil", "Surat masuk tersimpan!")
        self.tampilData()
        self.kosongkan()

    # =================================================================
    def ubah(self):
        self.db.ubahSuratMasuk(
            self.txtAgenda.text(),
            self.txtNoSurat.text(),
            self.txtTanggal.text(),
            self.txtAsalSurat.text(),
        )
        QMessageBox.information(self, "Berhasil", "Data surat masuk diubah!")
        self.tampilData()
        self.kosongkan()

    # =================================================================
    def hapus(self):
        self.db.hapusSuratMasuk(self.txtAgenda.text())
        QMessageBox.information(self, "Berhasil", "Data surat masuk dihapus!")
        self.tampilData()
        self.kosongkan()

    # =================================================================
    def kosongkan(self):
        self.txtAgenda.clear()
        self.txtNoSurat.clear()
        self.txtAsalSurat.clear()
        self.txtTanggal.setDate(self.txtTanggal.minimumDate())
