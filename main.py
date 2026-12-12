import sys
import dbconnect

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import QStandardItemModel, QStandardItem

from admin_order import Ui_MainWindow as adminOrder
from user_order import Ui_MainWindow as userOrder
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

    global mainUi, mainWin, role,user_id
    role = user[0]
    user_id = user[0]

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
        mainUi.pushButton_6.clicked.connect(make_order)

    mainUi.pushButton_5.clicked.connect(logout)
    mainUi.pushButton_4.clicked.connect(open_orders)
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


def open_orders():
    global orderWin, orderUi
    mainWin.close()
    orderWin = QMainWindow()

    if role == 1:
        orderUi = adminOrder()
        orderUi.setupUi(orderWin)
        orderUi.pushButton_6.clicked.connect(remove_order)
    else:
        orderUi = userOrder()
        orderUi.setupUi(orderWin)
        orderUi.pushButton_6.clicked.connect(back_to_catalog)
    orderUi.pushButton_4.clicked.connect(back_to_catalog)
    orderUi.pushButton_5.clicked.connect(logout_orders)
    set_table_orders()
    orderWin.show()



def back_to_catalog():
    orderWin.close()
    set_table_goods()
    mainWin.show()


def logout_orders():
    orderWin.close()
    ui.lineEdit.clear()
    ui.lineEdit_2.clear()
    window.show()




def make_order():
    row = mainUi.tableView.currentIndex().row()
    if row < 0:
        return

    model = mainUi.tableView.model()
    product_id = model.item(row, 0).text()
    price = model.item(row, 5).text()
    stok = int(model.item(row, 6).text())

    if stok <= 0:
        return

    dbconnect.create_order(user_id, product_id, price)
    set_table_goods()

def set_table_orders():
    orders = dbconnect.load_orders() if role == 1 else dbconnect.load_orders(user_id)
    model = QStandardItemModel()
    model.setHorizontalHeaderLabels(['ID', 'Дата', 'Покупатель', 'Товар', 'Кол-во', 'Сумма'])

    for order in orders:
        row = []
        for value in order:
            row.append(QStandardItem(str(value)))
        model.appendRow(row)

    orderUi.tableView.setModel(model)

def remove_order():
    row = orderUi.tableView.currentIndex().row()
    if row < 0:
        return

    model = orderUi.tableView.model()
    order_id = model.item(row, 0).text()
    dbconnect.delete_order(order_id)
    model.removeRow(row)


app = QApplication(sys.argv)
window = QMainWindow()
ui = loginWindow()
ui.setupUi(window)
ui.pushButton.clicked.connect(login)

window.show()
app.exec()
