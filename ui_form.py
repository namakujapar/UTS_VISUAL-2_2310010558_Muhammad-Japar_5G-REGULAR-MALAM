# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionPegawai = QAction(MainWindow)
        self.actionPegawai.setObjectName(u"actionPegawai")
        self.actionSurat_Masuk = QAction(MainWindow)
        self.actionSurat_Masuk.setObjectName(u"actionSurat_Masuk")
        self.actionSurat_Keluar = QAction(MainWindow)
        self.actionSurat_Keluar.setObjectName(u"actionSurat_Keluar")
        self.actionDisposisi = QAction(MainWindow)
        self.actionDisposisi.setObjectName(u"actionDisposisi")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 25))
        self.menuHalaman_Utama = QMenu(self.menubar)
        self.menuHalaman_Utama.setObjectName(u"menuHalaman_Utama")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman_Utama.menuAction())
        self.menuHalaman_Utama.addAction(self.actionPegawai)
        self.menuHalaman_Utama.addAction(self.actionSurat_Masuk)
        self.menuHalaman_Utama.addAction(self.actionSurat_Keluar)
        self.menuHalaman_Utama.addAction(self.actionDisposisi)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionPegawai.setText(QCoreApplication.translate("MainWindow", u"Pegawai", None))
        self.actionSurat_Masuk.setText(QCoreApplication.translate("MainWindow", u"Surat Masuk", None))
        self.actionSurat_Keluar.setText(QCoreApplication.translate("MainWindow", u"Surat Keluar", None))
        self.actionDisposisi.setText(QCoreApplication.translate("MainWindow", u"Disposisi", None))
        self.menuHalaman_Utama.setTitle(QCoreApplication.translate("MainWindow", u"Halaman Utama", None))
    # retranslateUi

