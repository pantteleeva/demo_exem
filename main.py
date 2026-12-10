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

def logout():
    window.close()
    mainWin.hide()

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
    mainUi.pushButton_5.clicked.connect(logout)
    mainUi.pushButton_3.clicked.connect(delete)
    mainUi.pushButton_4.clicked.connect(open_order)
    set_table_goods()

def set_table_goods():
    model = QStandardItemModel()
    model.setHorizontalHeaderLabels(["ID","Название","Категория","Бренд","Кол-во","Единица измерения"])
    goods = dbconnect.load_goods()

    for good in goods:
        row = []
        for value in good:
            item = QStandardItem(str(value))
            row.append(item)
        model.appendRow(row)

    mainUi.tableView.setModel(model)

def delete():
    row = mainUi.tableView.currentIndex().row()


    if row < 0:
        return

    model = mainUi.tableView.model()
    good_id = model.item(row, 0).text()
    dbconnect.delete_goods(good_id)
    model.removeRow(row)

def open_order():
    global mainUi, mainWin
    mainWin = QMainWindow()
    mainUi = admin_order()

    mainUi.setupUi(mainWin)
    mainWin.show()
    mainUi.pushButton_4.clicked.connect(open_catalog)
    window.close()

def open_catalog():
    global mainUi, mainWin
    mainWin = QMainWindow()
    mainUi = admin_window()

    mainUi.setupUi(mainWin)
    mainWin.show()
    set_table_goods()
    window.close()

app = QApplication(sys.argv)
window = QMainWindow()
ui = login_window()
ui.setupUi(window)
window.show()
ui.pushButton.clicked.connect(login)
app.exec()


