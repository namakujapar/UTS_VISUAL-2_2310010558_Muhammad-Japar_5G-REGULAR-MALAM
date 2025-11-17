# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formsuratkeluar.ui'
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
from PySide6.QtWidgets import (QApplication, QDateEdit, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(492, 370)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(10, 10, 371, 131))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.nomorSuratKantorLabel = QLabel(self.formLayoutWidget)
        self.nomorSuratKantorLabel.setObjectName(u"nomorSuratKantorLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.nomorSuratKantorLabel)

        self.nomorSuratKantorLineEdit = QLineEdit(self.formLayoutWidget)
        self.nomorSuratKantorLineEdit.setObjectName(u"nomorSuratKantorLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.nomorSuratKantorLineEdit)

        self.tanggalKeluarLabel = QLabel(self.formLayoutWidget)
        self.tanggalKeluarLabel.setObjectName(u"tanggalKeluarLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.tanggalKeluarLabel)

        self.tanggalKeluarDateEdit = QDateEdit(self.formLayoutWidget)
        self.tanggalKeluarDateEdit.setObjectName(u"tanggalKeluarDateEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.tanggalKeluarDateEdit)

        self.tujuanSuratLabel = QLabel(self.formLayoutWidget)
        self.tujuanSuratLabel.setObjectName(u"tujuanSuratLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.tujuanSuratLabel)

        self.tujuanSuratLineEdit = QLineEdit(self.formLayoutWidget)
        self.tujuanSuratLineEdit.setObjectName(u"tujuanSuratLineEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.tujuanSuratLineEdit)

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
        self.tableWidget.setGeometry(QRect(10, 150, 371, 192))
        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(390, 50, 90, 29))
        self.pushButton_2 = QPushButton(Form)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(390, 90, 90, 29))
        self.pushButton_3 = QPushButton(Form)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(390, 130, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.nomorSuratKantorLabel.setText(QCoreApplication.translate("Form", u"Nomor Surat Kantor", None))
        self.tanggalKeluarLabel.setText(QCoreApplication.translate("Form", u"Tanggal Keluar", None))
        self.tujuanSuratLabel.setText(QCoreApplication.translate("Form", u"Tujuan Surat", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"New Column", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nomor Surat Kantor", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Tujuan Surat", None));
        self.pushButton.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"Edit", None))
    # retranslateUi

