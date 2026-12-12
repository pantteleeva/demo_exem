import pymysql


def get_db_connection():
    return pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        passwd="",
        db="offece",
        charset="utf8",
    )


def check_users(login, password):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, id_role FROM users WHERE login=%s AND password=%s", (login, password))
            return cursor.fetchone()
    finally:
        conn.close()


def load_goods():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT p.id, p.name, c.name, pr.name, p.color, p.price, p.stok, u.name
                FROM products p
                JOIN category c ON p.category_id = c.id
                JOIN production pr ON p.production_id = pr.id
                JOIN unit u ON p.unit_id = u.id
            """)
            return cursor.fetchall()
    finally:
        conn.close()


def get_good(good_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT name, price, stok, color, image, category_id, production_id, unit_id FROM products WHERE id=%s",
                (good_id,)
            )
            return cursor.fetchone()
    finally:
        conn.close()


def load_dict(table):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(f"SELECT id, name FROM {table}")
            return cursor.fetchall()
    finally:
        conn.close()


def add_goods(data):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO products (name, price, stok, color, image, category_id, production_id, unit_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                data
            )
        conn.commit()
    finally:
        conn.close()


def update_goods(data):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE products SET name=%s, price=%s, stok=%s, color=%s, image=%s, category_id=%s, production_id=%s, unit_id=%s WHERE id=%s",
                data
            )
        conn.commit()
    finally:
        conn.close()


def delete_goods(good_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM products WHERE id=%s", (good_id,))
        conn.commit()
    finally:
        conn.close()

def create_order(user_id, product_id, price):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO orders (date, id_user, total_price) VALUES (CURDATE(), %s, %s)",
                (user_id, price)
            )
            order_id = cursor.lastrowid
            cursor.execute(
                "INSERT INTO order_product (id_order, id_product, quantity, price_at_purchase) VALUES (%s, %s, 1, %s)",
                (order_id, product_id, price)
            )
            cursor.execute(
                "UPDATE products SET stok = stok - 1 WHERE id = %s AND stok > 0",
                (product_id,)
            )
        conn.commit()
    finally:
        conn.close()

def load_orders(user_id=None):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
                SELECT o.id, o.date, u.name, p.name, op.quantity, o.total_price
                FROM orders o
                JOIN users u ON o.id_user = u.id
                JOIN order_product op ON op.id_order = o.id
                JOIN products p ON op.id_product = p.id
            """
            if user_id:
                cursor.execute(sql + " WHERE o.id_user = %s", (user_id,))
            else:
                cursor.execute(sql)
            return cursor.fetchall()
    finally:
        conn.close()

def delete_order(order_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM order_product WHERE id_order = %s", (order_id,))
            cursor.execute("DELETE FROM orders WHERE id = %s", (order_id,))
        conn.commit()
    finally:
        conn.close()