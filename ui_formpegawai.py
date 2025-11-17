# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formpegawai.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(683, 360)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 20, 451, 111))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDPegawaiLabel = QLabel(self.formLayoutWidget)
        self.iDPegawaiLabel.setObjectName(u"iDPegawaiLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDPegawaiLabel)

        self.iDPegawaiLineEdit = QLineEdit(self.formLayoutWidget)
        self.iDPegawaiLineEdit.setObjectName(u"iDPegawaiLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.iDPegawaiLineEdit)

        self.namaLengkapLabel = QLabel(self.formLayoutWidget)
        self.namaLengkapLabel.setObjectName(u"namaLengkapLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaLengkapLabel)

        self.jabatanLabel = QLabel(self.formLayoutWidget)
        self.jabatanLabel.setObjectName(u"jabatanLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.jabatanLabel)

        self.jabatanComboBox = QComboBox(self.formLayoutWidget)
        self.jabatanComboBox.addItem("")
        self.jabatanComboBox.addItem("")
        self.jabatanComboBox.addItem("")
        self.jabatanComboBox.addItem("")
        self.jabatanComboBox.setObjectName(u"jabatanComboBox")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.jabatanComboBox)

        self.namaLengkapLineEdit = QLineEdit(self.formLayoutWidget)
        self.namaLengkapLineEdit.setObjectName(u"namaLengkapLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.namaLengkapLineEdit)

        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 3):
            self.tableWidget.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(50, 140, 381, 192))
        self.simpanButton = QPushButton(Form)
        self.simpanButton.setObjectName(u"simpanButton")
        self.simpanButton.setGeometry(QRect(520, 110, 90, 29))
        self.ubahButton = QPushButton(Form)
        self.ubahButton.setObjectName(u"ubahButton")
        self.ubahButton.setGeometry(QRect(520, 160, 90, 29))
        self.hapusButton = QPushButton(Form)
        self.hapusButton.setObjectName(u"hapusButton")
        self.hapusButton.setGeometry(QRect(520, 210, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iDPegawaiLabel.setText(QCoreApplication.translate("Form", u"ID Pegawai", None))
        self.namaLengkapLabel.setText(QCoreApplication.translate("Form", u"Nama Lengkap", None))
        self.jabatanLabel.setText(QCoreApplication.translate("Form", u"Jabatan", None))
        self.jabatanComboBox.setItemText(0, QCoreApplication.translate("Form", u"Ketua Tim", None))
        self.jabatanComboBox.setItemText(1, QCoreApplication.translate("Form", u"Wakil Ketua", None))
        self.jabatanComboBox.setItemText(2, QCoreApplication.translate("Form", u"Sekertaris", None))
        self.jabatanComboBox.setItemText(3, QCoreApplication.translate("Form", u"Bendahara", None))

        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Pegawai", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Lengkap", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Jabatan", None));
        self.simpanButton.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.ubahButton.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.hapusButton.setText(QCoreApplication.translate("Form", u"Hapus", None))
    # retranslateUi

