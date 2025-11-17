# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'disposisi.ui'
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
    QTableWidget, QTableWidgetItem, QTextEdit, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(499, 494)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 10, 461, 161))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.nomorAgendaLabel = QLabel(self.formLayoutWidget)
        self.nomorAgendaLabel.setObjectName(u"nomorAgendaLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.nomorAgendaLabel)

        self.nomorAgendaLineEdit = QLineEdit(self.formLayoutWidget)
        self.nomorAgendaLineEdit.setObjectName(u"nomorAgendaLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.nomorAgendaLineEdit)

        self.textEdit = QTextEdit(self.formLayoutWidget)
        self.textEdit.setObjectName(u"textEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.textEdit)

        self.nomorAgendaLabel_2 = QLabel(self.formLayoutWidget)
        self.nomorAgendaLabel_2.setObjectName(u"nomorAgendaLabel_2")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.nomorAgendaLabel_2)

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
        self.tableWidget.setGeometry(QRect(60, 290, 381, 192))
        self.formLayoutWidget_2 = QWidget(Form)
        self.formLayoutWidget_2.setObjectName(u"formLayoutWidget_2")
        self.formLayoutWidget_2.setGeometry(QRect(20, 190, 461, 31))
        self.formLayout_2 = QFormLayout(self.formLayoutWidget_2)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setContentsMargins(0, 0, 0, 0)
        self.batasWaktuDateEdit = QDateEdit(self.formLayoutWidget_2)
        self.batasWaktuDateEdit.setObjectName(u"batasWaktuDateEdit")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.batasWaktuDateEdit)

        self.batasWaktuLabel = QLabel(self.formLayoutWidget_2)
        self.batasWaktuLabel.setObjectName(u"batasWaktuLabel")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.batasWaktuLabel)

        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(20, 240, 90, 29))
        self.pushButton_2 = QPushButton(Form)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(210, 240, 90, 29))
        self.pushButton_3 = QPushButton(Form)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(390, 240, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.nomorAgendaLabel.setText(QCoreApplication.translate("Form", u"Nomor Agenda", None))
        self.nomorAgendaLabel_2.setText(QCoreApplication.translate("Form", u"Intruksi Disposisi", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"New Column", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nomor Aganda", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Batas Waktu", None));
        self.batasWaktuLabel.setText(QCoreApplication.translate("Form", u"Batas Waktu", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"Edit", None))
    # retranslateUi

