from contact_data import create_table, add_contact_db, get_all_contacts, delete_contact_db, update_contact_db

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone 
        self.email = email

    def to_row(self):
        return [self.name, self.phone, self.email]
    
    def show_info(self):
        print(f"Name: {self.name} | Phone: {self.phone} | Email: {self.email}")

class PhoneBook:
    # Thêm liên hệ
    @staticmethod
    def add_contact():
        print("\n<--- THÊM LIÊN HỆ --->")
        print('=' * 15)
        print("<- TÊN LIÊN HỆ ->")
        while True:
            name = input("Tên: ").strip()
            if not name:
                print("Lỗi: Tên không được để trống")
            else:
                break
        print('=' * 15)
        print("<- SỐ ĐIỆN THOẠI LIÊN HỆ ->")
        contacts_data = get_all_contacts()
        existing_phones = [c[2] for c in contacts_data]
        while True:
            phone = input("Số điện thoại: ")
            if not phone.isdigit():
                print("Lỗi: chỉ nhập số")
            elif phone in existing_phones:
                print(f"Lỗi: số {phone} tồn tại trong danh bạ")
            else:
                break
        print('=' * 15)
        while True:
            email = input("Email: ")
            if '@' not in email:
                print("Lỗi: email không đúng")
            else:
                break
        add_contact_db(name, phone, email)
        print('=' * 15)
        print("\nĐã thêm thành công✅")
    # Xóa liên hệ
    @staticmethod
    def remove_contact():
        print("\n<--- XÓA LIÊN HỆ --->")
        print('=' * 15)
        contacts_data = get_all_contacts()
        if not contacts_data:
            print("Danh Bạ Trống")
            return
        else:
            for i, contact in enumerate(contacts_data):
                print(f"{i+1}) Name: {contact[1]} | Phone: {contact[2]} | Email: {contact[3]}")
            while True:
                try:
                    chosen_remove_contact = int(input("Nhập số thứ tự của liên hệ muốn xóa: "))
                    if 1 <= chosen_remove_contact <= len(contacts_data):
                        break
                    print(f"Lỗi: chỉ nhập số từ 1 - {len(contacts_data)}")
                except ValueError:
                    print("Lỗi, chỉ nhập số")
            deleted_name = contacts_data[chosen_remove_contact - 1][1]
            delete_contact_db(contacts_data[chosen_remove_contact - 1][0])
            print('=' * 15)
            print(f"\nĐã xóa thành công '{deleted_name}'✅")
    # Tìm liên hệ 
    @staticmethod
    def search_contact():
        print("\n<--- TÌM LIÊN HỆ --->")
        print('=' * 15)
        contacts_data = get_all_contacts()
        if not contacts_data:
            print("Danh Bạ Trống")
            return
        else:
            for i, contact in enumerate(contacts_data):
                print(f"{i+1}) Name: {contact[1]}")
            while True:
                try:
                    chosen_contact = int(input("Nhập số thứ tự của liên hệ muốn xem chi tiết: "))
                    if 1 <= chosen_contact <= len(contacts_data):
                        break
                    print(f"Lỗi: chỉ nhập số từ 1 - {len(contacts_data)}")
                except ValueError:
                    print("Lỗi, chỉ nhập số")
            contact_info = contacts_data[chosen_contact - 1]
            contact_obj = Contact(contact_info[1], contact_info[2], contact_info[3])
            contact_obj.show_info()
    # Xem tất cả liên hệ
    @staticmethod
    def show_all_contact():
        print("\n<--- TẤT CẢ LIÊN HỆ --->")
        print('=' * 15)
        contacts_data = get_all_contacts()
        if not contacts_data:
            print("Danh Bạ Trống")
            return
        else:
            for i, contact in enumerate(contacts_data):
                print(f"{i+1}) Name: {contact[1]} | Phone: {contact[2]} | Email: {contact[3]}")
    # Cập nhật liên hệ
    @staticmethod
    def update_contact():
        print("\n<--- CẬP NHẬT LIÊN HỆ --->")
        print("=" * 15)
        contacts_data = get_all_contacts()
        if not contacts_data:
            print("Danh Bạ Trống")
            return
        else:
            for i, contact in enumerate(contacts_data):
                print(f"{i+1}) Name: {contact[1]} | Phone: {contact[2]} | Email: {contact[3]}")         
            while True:
                try:
                    chosen_contact = int(input("Nhập số thứ tự của liên hệ muốn cập nhật: "))
                    if 1 <= chosen_contact <= len(contacts_data):
                        break
                    print(f"Lỗi: chỉ nhập số từ 1 - {len(contacts_data)}")
                except ValueError:
                    print("Lỗi: chỉ nhập số")
            print("\n<--- DANH MỤC CẦN CẬP NHẬT --->")
            print("=" * 15)
            print("1) Tên Liên Hệ \n2) Số Điện Thoại \n3) Email")
            while True:
                print("=" * 15)
                try:
                    chosen_categories = int(input("Chọn số danh mục cần thiết (1 - 3): "))
                    print("=" * 15)
                    if chosen_categories == 1:
                        print("\n<--- Cập Nhật Tên Liên Hệ Mới --->")
                        print("=" * 15)
                        new_name = input("Tên Mới: ").strip()
                        if not new_name:
                            print("=" * 15)
                            print("Lỗi: tên không được để trống")
                        else:
                            print("=" * 15)
                            print("Đã Cập Nhật Thành Công")
                            id_real = contacts_data[chosen_contact - 1][0]
                            update_contact_db(id_real, "name", new_name)
                            break
                    elif chosen_categories == 2:
                        print("\n<--- Cập Nhật Số Điện Thoại Mới --->")
                        try:
                            new_phone = input("Số Điện Thoại Mới: ")
                            if not new_phone.isdigit():
                                print("Lỗi: chỉ nhập số")
                            else:
                                id_real = contacts_data[chosen_contact - 1][0]
                                print("=" * 15)
                                print("Đã Cập Nhật Thành Công")
                                update_contact_db(id_real, "phone", new_phone)
                                break
                        except ValueError:
                            print("Lỗi: chỉ nhập số")
                    elif chosen_categories == 3:
                        print("\n<--- Cập Nhật Email Mới --->")
                        new_email = input("Email Mới: ")
                        if '@' not in new_email:
                            print("Lỗi: email không đúng")
                        else:
                            id_real = contacts_data[chosen_contact - 1][0]
                            print("=" * 15)
                            print("Đã Cập Nhật Thành Công")
                            update_contact_db(id_real, "email", new_email)
                            break
                    else:
                        print("Lỗi: chỉ nhập từ 1 - 3")
                except ValueError:
                    print("Lỗi: chỉ nhập số")


        
      




        


