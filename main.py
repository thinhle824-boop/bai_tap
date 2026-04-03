class Sach:
    def __init__(self, ma_sach, ten_sach, tac_gia, trang_thai = True):
        self.ma_sach = ma_sach
        self.ten_sach = ten_sach
        self.tac_gia = tac_gia
        self.trang_thai = trang_thai

    def hien_thi_chi_tiet(self):
        trang_thai_muon = "Còn sách" if self.trang_thai else "Đã mượn"
        print(f"Mã sách: {self.ma_sach}")
        print(f"Tên sách: {self.ten_sach}")
        print(f"Tác giả: {self.tac_gia}")
        print(f"Trạng thái: {self.trang_thai_str}")

class Thuvien:
    def __init__(self):
        self.danh_sach_sach = []

    def them_sach(self, sach):
        self.danh_sach_sach.append(sach)
        print("Thêm sách thành công")

    def hien_thi_tat_ca(self):
        if not self.danh_sach_sach:
            print("Thư viện chưa có sách này")
        else:
            for sach in self.danh_sach_sach:
                sach.hien_thi_chi_tiet()
    
    def tim_sach_theo_ten(self, ten):
        sach_can_tim = []
        for sach in self.danh_sach_sach:
            if ten.lower() in sach.ten_sach.lower():
                sach_can_tim.append(sach)
        if sach_can_tim:
            print("Sách cần tìm kiếm: ")
            for sach in sach_can_tim:
                sach.hien_thi_chi_tiet_tiet()
        else:
            print("Không tìm thấy sách")

    def cho_muon_sach(self, ma_sach):
        for sach in self.danh_sach_sach:
            if sach.ma_sach == ma_sach:
                if sach.trang_thai:
                    sach.trang_thai = False
                    print("Đã mượn được sách")
                else:
                    print("Sách đã được mượn")
        print("Không tìm thấy sách")

    def tra_sach(self, ma_sach):
        for sach in self.danh_sach_sach:
            if sach.ma_sach == ma_sach:
                sach.trang_thai = True
                print("Trả sách thành công")
        print("không tìm thấy sách")

def menu():
    print("Quản lý thư viện")
    print("1. Thêm sách")
    print("2. Hiển thị tất cả sách")
    print("3. Tìm sách theo tên")
    print("4. Mượn sách")
    print("5. Trả sách")
    print("6. Thoát chương trình")

tv = Thuvien()
while True:
    menu()
    lua_chon = input("Nhập lựa chọn: ")
    if lua_chon == "1":
        ma = input("Nhập mã sách: ")
        ten = input("Nhập tên sách: ")
        tac_gia = input("Nhập tác giả: ")
        sach = Sach(ma, ten, tac_gia)
        tv.them_sach(sach)
    elif lua_chon == "2":
        tv.hien_thi_tat_ca()
    elif lua_chon == "3":
        ten = input("Nhập tên sách cần tìm: ")
        tv.tim_sach_theo_ten(ten)
    elif lua_chon == "4":
        ma = input("Nhập mã sách cần mượn: ")
        tv.cho_muon_sach(ma)
    elif lua_chon == "5":
        ma = input("Nhập mã cần trả sách: ")
        tv.tra_sach(ma)
    elif lua_chon == "6":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ")