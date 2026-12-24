# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Player_View.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QListWidget,
    QListWidgetItem, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_Player_View(object):
    def setupUi(self, Player_View):
        if not Player_View.objectName():
            Player_View.setObjectName(u"Player_View")
        Player_View.setWindowModality(Qt.WindowModality.NonModal)
        Player_View.resize(817, 630)
        self.horizontalLayout = QHBoxLayout(Player_View)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.listWidget_PlayerView = QListWidget(Player_View)
        self.listWidget_PlayerView.setObjectName(u"listWidget_PlayerView")

        self.horizontalLayout.addWidget(self.listWidget_PlayerView)

        self.verticalLayout_buttons = QVBoxLayout()
        self.verticalLayout_buttons.setObjectName(u"verticalLayout_buttons")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_buttons.addItem(self.verticalSpacer)

        self.pushButton_close = QPushButton(Player_View)
        self.pushButton_close.setObjectName(u"pushButton_close")

        self.verticalLayout_buttons.addWidget(self.pushButton_close)


        self.horizontalLayout.addLayout(self.verticalLayout_buttons)


        self.retranslateUi(Player_View)

        QMetaObject.connectSlotsByName(Player_View)
    # setupUi

    def retranslateUi(self, Player_View):
        Player_View.setWindowTitle(QCoreApplication.translate("Player_View", u"Player View", None))
        self.pushButton_close.setText(QCoreApplication.translate("Player_View", u"Close (Esc)", None))
    # retranslateUi

