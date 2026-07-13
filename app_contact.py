from fastapi import FastAPI
from contact_data import get_all_contacts,add_contact_db, delete_contact_db, update_contact_db
from pydantic import BaseModel

app = FastAPI()
# lấy dữ liệu
@app.get("/contacts")
def get_contact():
    return get_all_contacts()
# tạo dữ liệu
class ContactInput(BaseModel):
    name: str
    phone: str
    email: str
# tạo dữ liệu
@app.post("/contacts")
def create_contact(contact: ContactInput):
    add_contact_db(contact.name, contact.phone, contact.email)
    return {"message": "Đã Thêm Thành Công"}
# xóa dữ liệu
@app.delete("/contacts/{contact_id}")
def remove_contact(contact_id: int):
    delete_contact_db(contact_id)
    return {"message": "Đã Xóa Thành Công"}
# cập nhật dữ liệu
class ContactUpd(BaseModel):
    field: str
    new_value: str

@app.put("/contacts/{contact_id}")
def modify_contact(contact_id: int, update: ContactUpd):
    update_contact_db(contact_id, update.field, update.new_value)
    return {"message": "Đã cập nhật thành công"}