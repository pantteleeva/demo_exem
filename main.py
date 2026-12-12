import sys
import dbconnect

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import QStandardItemModel, QStandardItem

from login_window import Ui_MainWindow as loginWindow
from admin_window import Ui_MainWindow as adminWindow
from user_window import Ui_MainWindow as userWindow
from add_window import Ui_MainWindow as addWindow


def logout():
    mainWin.close()
    ui.lineEdit.clear()
    ui.lineEdit_2.clear()
    window.show()


def login():
    login_text = ui.lineEdit.text()
    password = ui.lineEdit_2.text()
    user = dbconnect.check_users(login_text, password)

    if not user:
        return

    global mainUi, mainWin

    window.close()
    mainWin = QMainWindow()

    if user[0] == 1:
        mainUi = adminWindow()
        mainUi.setupUi(mainWin)
        mainUi.pushButton.clicked.connect(lambda: open_good(False))
        mainUi.pushButton_2.clicked.connect(lambda: open_good(True))
        mainUi.pushButton_3.clicked.connect(delete_good)
    else:
        mainUi = userWindow()
        mainUi.setupUi(mainWin)

    mainUi.pushButton_5.clicked.connect(logout)
    set_table_goods()
    mainWin.show()


def set_table_goods():
    goods = dbconnect.load_goods()
    model = QStandardItemModel()
    model.setHorizontalHeaderLabels(['ID', 'Название', 'Категория', 'Бренд', 'Цвет', 'Цена', 'Количество', 'Ед. изм.'])

    for good in goods:
        row = []
        for value in good:
            item = QStandardItem(str(value))
            row.append(item)
        model.appendRow(row)

    mainUi.tableView.setModel(model)


def open_good(edit=False):
    global addWin, addUi
    good_id = None

    if edit:
        row = mainUi.tableView.currentIndex().row()
        if row < 0:
            return
        good_id = mainUi.tableView.model().item(row, 0).text()

    addWin = QMainWindow()
    addUi = addWindow()
    addUi.setupUi(addWin)

    for cid, name in dbconnect.load_dict("category"):
        addUi.comboBox.addItem(name, cid)

    for pid, name in dbconnect.load_dict("production"):
        addUi.comboBox_2.addItem(name, pid)

    for uid, name in dbconnect.load_dict("unit"):
        addUi.comboBox_3.addItem(name, uid)

    if edit:
        g = dbconnect.get_good(good_id)
        addUi.lineEdit.setText(str(g[0]))
        addUi.lineEdit_3.setText(str(g[1]))
        addUi.spinBox.setValue(int(g[2]))
        addUi.lineEdit_4.setText(str(g[3]))
        addUi.lineEdit_5.setText(str(g[4]))
        addUi.comboBox.setCurrentIndex(addUi.comboBox.findData(g[5]))
        addUi.comboBox_2.setCurrentIndex(addUi.comboBox_2.findData(g[6]))
        addUi.comboBox_3.setCurrentIndex(addUi.comboBox_3.findData(g[7]))
        addUi.pushButton.setText("Сохранить")
    else:
        addUi.lineEdit_5.setText("img/1.png")
        addUi.pushButton.setText("Добавить")

    def save():
        data = (
            addUi.lineEdit.text(),
            addUi.lineEdit_3.text(),
            addUi.spinBox.value(),
            addUi.lineEdit_4.text(),
            addUi.lineEdit_5.text(),
            addUi.comboBox.currentData(),
            addUi.comboBox_2.currentData(),
            addUi.comboBox_3.currentData(),
        )
        if edit:
            dbconnect.update_goods(data + (good_id,))
        else:
            dbconnect.add_goods(data)

        set_table_goods()
        addWin.close()

    addUi.pushButton.clicked.connect(save)
    addWin.show()


def delete_good():
    row = mainUi.tableView.currentIndex().row()
    if row < 0:
        return

    model = mainUi.tableView.model()
    good_id = model.item(row, 0).text()
    dbconnect.delete_goods(good_id)
    model.removeRow(row)


app = QApplication(sys.argv)
window = QMainWindow()
ui = loginWindow()
ui.setupUi(window)
ui.pushButton.clicked.connect(login)

window.show()
app.exec()
