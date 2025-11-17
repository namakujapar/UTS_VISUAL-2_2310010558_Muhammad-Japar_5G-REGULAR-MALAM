# disposisi.py
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

from cruddisposisi import cruddisposisi

class disposisi(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # === Load UI ===
        file_ui = QFile("disposisi.ui")     # ← NAMA FILE YANG BENAR!
        file_ui.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file_ui, self)
        file_ui.close()

        # CRUD
        self.db = cruddisposisi()

        # Ambil objek UI
        self.txtAgenda = self.ui.nomorAgendaLineEdit
        self.txtInstruksi = self.ui.textEdit
        self.txtBatas = self.ui.batasWaktuDateEdit
        self.tbl = self.ui.tableWidget

        # Tombol
        self.ui.pushButton.clicked.connect(self.simpan)
        self.ui.pushButton_2.clicked.connect(self.hapus)
        self.ui.pushButton_3.clicked.connect(self.ubah)

        # Klik tabel
        self.tbl.cellClicked.connect(self.tampilKeInput)

        self.tampilData()
        self.show()

    def tampilData(self):
        data = self.db.tampilDisposisi()

        self.tbl.setRowCount(len(data))
        self.tbl.setColumnCount(3)
        self.tbl.setHorizontalHeaderLabels([
            "Nomor Agenda", "Instruksi", "Batas Waktu"
        ])

        for r, row in enumerate(data):
            self.tbl.setItem(r, 0, QTableWidgetItem(str(row[1])))
            self.tbl.setItem(r, 1, QTableWidgetItem(str(row[2])))
            self.tbl.setItem(r, 2, QTableWidgetItem(str(row[4])))

        self.tbl.resizeColumnsToContents()

    def tampilKeInput(self, row, col):
        self.txtAgenda.setText(self.tbl.item(row, 0).text())
        self.txtInstruksi.setPlainText(self.tbl.item(row, 1).text())
        self.txtBatas.setDate(
            self.txtBatas.date().fromString(
                self.tbl.item(row, 2).text(), "yyyy-MM-dd"
            )
        )

    def simpan(self):
        self.db.simpanDisposisi(
            self.txtAgenda.text(),
            self.txtInstruksi.toPlainText(),
            None,
            self.txtBatas.text()
        )
        QMessageBox.information(self, "OK", "Data disposisi disimpan!")
        self.tampilData()
        self.kosongkan()

    def ubah(self):
        row = self.tbl.currentRow()
        id_disposisi = self.db.tampilDisposisi()[row][0]

        self.db.ubahDisposisi(
            id_disposisi,
            self.txtAgenda.text(),
            self.txtInstruksi.toPlainText(),
            None,
            self.txtBatas.text()
        )
        QMessageBox.information(self, "OK", "Data disposisi diubah!")
        self.tampilData()
        self.kosongkan()

    def hapus(self):
        row = self.tbl.currentRow()
        id_disposisi = self.db.tampilDisposisi()[row][0]

        self.db.hapusDisposisi(id_disposisi)
        QMessageBox.information(self, "OK", "Data disposisi dihapus!")
        self.tampilData()
        self.kosongkan()

    def kosongkan(self):
        self.txtAgenda.clear()
        self.txtInstruksi.clear()
        self.txtBatas.setDate(self.txtBatas.minimumDate())
