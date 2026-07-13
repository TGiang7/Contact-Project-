import pytest
import sqlite3
import os

from contact_data import create_table, add_contact_db, get_all_contacts, delete_contact_db, update_contact_db

test_data = 'test_contacts.db'
def setup_function():
    if os.path.exists(test_data):
        os.remove(test_data)
    create_table(db_name=test_data)

# test thêm liên hệ
def test_add_contact():
    add_contact_db('Nguyen Uyen My', '098768253', 'my28@gmail.com', db_name=test_data)

    contacts = get_all_contacts(db_name=test_data)
    names = [c[1] for c in contacts]
    assert 'Nguyen Uyen My' in names

# test xóa liên hệ
def test_del_contact():
    add_contact_db('Se Bi Xoa', '98663310', 'testxoa36@gmail.com', db_name=test_data)
    contacts = get_all_contacts(db_name=test_data)
    id_real = contacts[0][0]

    delete_contact_db(id_real, db_name=test_data)

    contacts_after_del = get_all_contacts(db_name=test_data)
    assert len(contacts_after_del) == 0

# test trùng phone
def test_unique_phone_blocks_duplicate():
    add_contact_db('Dang Thu Nhat', '7645322', 'dtn11@gmail.com', db_name=test_data)

    with pytest.raises(sqlite3.IntegrityError):
        add_contact_db('Dang Thu Hai', '7645322', 'dth12@gmail.com', db_name=test_data)


