import sqlite3

# tạo bảng 
def create_table(db_name='contacts_data.db'):
    create_connector = sqlite3.connect(db_name)
    table_cursor = create_connector.cursor()
    table_cursor.execute('''
                    CREATE TABLE IF NOT EXISTS contacts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL UNIQUE,
                    email TEXT NOT NULL
                   )
            ''')
    create_connector.commit()
    create_connector.close()

# thêm liên hệ
def add_contact_db(name, phone, email, db_name='contacts_data.db'):
    add_connector = sqlite3.connect(db_name)
    add_cursor = add_connector.cursor()
    add_cursor.execute(
        "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
        (name, phone, email)
        )
    add_connector.commit()
    add_connector.close()
    
# load danh sách liên hệ
def get_all_contacts(db_name='contacts_data.db'):
    get_connector = sqlite3.connect(db_name)
    get_cursor = get_connector.cursor()
    get_cursor.execute(
        "SELECT * FROM contacts"
    )
    data = get_cursor.fetchall()
    get_connector.close()
    return data

# xóa liên hệ
def delete_contact_db(id, db_name='contacts_data.db'):
    del_connector = sqlite3.connect(db_name)
    del_cursor = del_connector.cursor()
    del_cursor.execute(
        "DELETE FROM contacts WHERE id = ?",
        (id, )
    )
    del_connector.commit()
    del_connector.close()

# cập nhật liên hệ
def update_contact_db(id, field, new_value, db_name='contacts_data.db'):
    upd_connector = sqlite3.connect(db_name)
    upd_cursor = upd_connector.cursor()
    upd_cursor.execute(
        f"UPDATE contacts SET {field} = ? WHERE id = ?",
        (new_value, id)
    )
    upd_connector.commit()
    upd_connector.close()