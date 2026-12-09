import sys
import dbconnect

from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtGui import QStandardItemModel, QStandardItem
from PySide6.QtCore import Qt

from admin_order import Ui_MainWindow as admin_order
from admin_window import Ui_MainWindow as admin_window
from login_window import Ui_MainWindow as login_window
from user_window import Ui_MainWindow as user_window
from user_order import Ui_MainWindow as user_order


def login():
    login = ui.lineEdit.text()
    password = ui.lineEdit_2.text()
    user = dbconnect.check_user(login, password)

    if not user:
        return

    global mainUi, mainWin
    mainWin = QMainWindow()
    window.close()
    mainWin.show()

    if user[0] == 1:

        mainUi = admin_window()
    else:
        mainUi = user_window()

    mainUi.setupUi(mainWin)

app = QApplication(sys.argv)
window = QMainWindow()
ui = login_window()
ui.setupUi(window)
window.show()
ui.pushButton.clicked.connect(login)
app.exec()


