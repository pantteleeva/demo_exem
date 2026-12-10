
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
            cursor.execute("""select products.id, products.name, category.name, production.name, products.stok, unit.name
            from products 
            left join category on products.category_id = category.id
            left join production on products.production_id = production.id
            left join unit on products.unit_id = unit.id""")
            return cursor.fetchall()
    finally:
        conn.close()

def delete_goods(good_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("delete from products where id=%s", good_id)
            conn.commit()
    finally:
        conn.close()