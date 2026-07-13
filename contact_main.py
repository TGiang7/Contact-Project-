import os
from contact_data import create_table
from contact_manager import PhoneBook

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nNhấn 'Enter' để tiếp tục..")
    
create_table()
while True:
    # Menu chức năng
    clear()
    print("\n<- DANH BẠ ->")
    print('=' * 15)
    print("➕ 1) Thêm Liên Hệ ➕")
    print('=' * 15)
    print("✖️ 2) Xóa Liên Hệ ✖️")
    print('=' * 15)
    print("🔍 3) Tìm Liên Hệ 🔍")
    print('=' * 15)
    print("📜 4) Danh Sách Liên Hệ 📜")
    print('=' * 15)
    print("❇️ 5) Cập Nhật Liên Hệ ❇️")
    print('=' * 15)
    print("❎6) Thoát❎")
    print('=' * 15)
    try:
        chosen = int(input("Chọn chức Năng Cần Thiết (1 - 6): "))
        if chosen == 1: 
            PhoneBook.add_contact()
        elif chosen == 2:
            PhoneBook.remove_contact()
        elif chosen == 3:
            PhoneBook.search_contact()
        elif chosen == 4:
            PhoneBook.show_all_contact()
        elif chosen == 5:
            PhoneBook.update_contact()
        elif chosen == 6:
            print("Kết thúc làm việc✅")
            break
        else:
            print("Lỗi: chỉ nhập từ 1 - 6")
        pause()
    except ValueError:
        print("Lỗi: chỉ nhập số")


