
from PySide6.QtWidgets import QDialog, QLabel
from PySide6.QtCore import QTimer, QSortFilterProxyModel
from ui.Player_View import Ui_Player_View

class PlayerViewDialog(QDialog):
    'a dumb view that gets updated just as the main view does'
    def __init__(self, parent=None):
        QDialog.__init__(self, parent)
        self.ui_main = parent
        self.ui = Ui_Player_View()
        self.ui.setupUi(self)
        # self.ui.listWidget_PlayerView.clicked.connect(pass)
        self.ui.pushButton_close.clicked.connect(self.close)


