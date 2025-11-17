# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formsuratmasuk.ui'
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
        Form.resize(642, 426)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(10, 10, 441, 171))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.nomorAgendaLabel = QLabel(self.formLayoutWidget)
        self.nomorAgendaLabel.setObjectName(u"nomorAgendaLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.nomorAgendaLabel)

        self.nomorAgendaLineEdit = QLineEdit(self.formLayoutWidget)
        self.nomorAgendaLineEdit.setObjectName(u"nomorAgendaLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.nomorAgendaLineEdit)

        self.nomorSuratMasukLabel = QLabel(self.formLayoutWidget)
        self.nomorSuratMasukLabel.setObjectName(u"nomorSuratMasukLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.nomorSuratMasukLabel)

        self.nomorSuratMasukLineEdit = QLineEdit(self.formLayoutWidget)
        self.nomorSuratMasukLineEdit.setObjectName(u"nomorSuratMasukLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.nomorSuratMasukLineEdit)

        self.tanggalMasukLabel = QLabel(self.formLayoutWidget)
        self.tanggalMasukLabel.setObjectName(u"tanggalMasukLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.tanggalMasukLabel)

        self.tanggalMasukDateEdit = QDateEdit(self.formLayoutWidget)
        self.tanggalMasukDateEdit.setObjectName(u"tanggalMasukDateEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.tanggalMasukDateEdit)

        self.asalSuratLabel = QLabel(self.formLayoutWidget)
        self.asalSuratLabel.setObjectName(u"asalSuratLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.asalSuratLabel)

        self.asalSuratLineEdit = QLineEdit(self.formLayoutWidget)
        self.asalSuratLineEdit.setObjectName(u"asalSuratLineEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.asalSuratLineEdit)

        self.tableWidgetsuratmasuk = QTableWidget(Form)
        if (self.tableWidgetsuratmasuk.columnCount() < 4):
            self.tableWidgetsuratmasuk.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidgetsuratmasuk.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidgetsuratmasuk.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidgetsuratmasuk.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidgetsuratmasuk.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableWidgetsuratmasuk.setObjectName(u"tableWidgetsuratmasuk")
        self.tableWidgetsuratmasuk.setGeometry(QRect(10, 190, 511, 192))
        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(500, 30, 90, 29))
        self.pushButton_2 = QPushButton(Form)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(500, 80, 90, 29))
        self.pushButton_3 = QPushButton(Form)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(500, 130, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.nomorAgendaLabel.setText(QCoreApplication.translate("Form", u"Nomor Agenda", None))
        self.nomorSuratMasukLabel.setText(QCoreApplication.translate("Form", u"Nomor Surat Masuk", None))
        self.tanggalMasukLabel.setText(QCoreApplication.translate("Form", u"Tanggal Masuk", None))
        self.asalSuratLabel.setText(QCoreApplication.translate("Form", u"Asal Surat", None))
        ___qtablewidgetitem = self.tableWidgetsuratmasuk.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"New Column", None));
        ___qtablewidgetitem1 = self.tableWidgetsuratmasuk.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Asal Surat", None));
        ___qtablewidgetitem2 = self.tableWidgetsuratmasuk.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nomor Agenda", None));
        ___qtablewidgetitem3 = self.tableWidgetsuratmasuk.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Tanggal Masuk", None));
        self.pushButton.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"Ubah", None))
    # retranslateUi

