
import pymysql

def get_db_connection():
    return pymysql.connect(
        host='localhost',
        port=3306,
        user='root',
        passwd='',
        db='offece',
        charset='utf8'
    )

def check_user(login,password):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("select id_role from users where login = %s and password = %s", (login,password))
            return cursor.fetchone()
    finally:
        conn.close()

def load_goods():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("select products.id, products.name, category.name, production.name, unit.name, products.stock from products left join category on products.category_id = category.id ")
            return cursor.fetchall()
    finally:
        conn.close()