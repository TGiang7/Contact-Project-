import sqlite3

# tạo bảng 
def create_table(db_name='test_data.db'):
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



# tạo khóa ngoại
def create_for_table(db_name='test_data.db'):
    fcreate_connector = sqlite3.connect(db_name)
    ftable_cursor = fcreate_connector.cursor()
    ftable_cursor.execute('''
        CREATE TABLE IF NOT EXISTS phone_num_table (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    contact_id INTEGER NOT NULL,
                    phone TEXT NOT NULL,
                    FOREIGN KEY (contact_id) REFERENCES contacts(id)    
            )
    '''  
    )
    fcreate_connector.commit()
    fcreate_connector.close()

def add_new_contact_with_phone(name, phones, email, db_name='test_data.db'):
    add_n_connector = sqlite3.connect(db_name)
    add_n_cursor = add_n_connector.cursor()
    add_n_cursor.execute(
        "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
            (name, phones[0], email)
    )
    contact_id = add_n_cursor.lastrowid

    for p in phones:
        add_n_cursor.execute(
            "INSERT INTO phone_num_table (contact_id, phone) VALUES (?, ?)",
            (contact_id, p)
                )
        
    add_n_connector.commit()
    add_n_connector.close()


def get_contact_with_phones(db_name='test_data.db'):
    phones_connector = sqlite3.connect(db_name)
    phones_cursor = phones_connector.cursor()
    phones_cursor.execute('''
        SELECT contacts.name, phone_num_table.phone
        FROM contacts
        JOIN phone_num_table ON contacts.id = phone_num_table.contact_id
                          ''')
    data_phones = phones_cursor.fetchall()
    phones_connector.close()
    return data_phones



