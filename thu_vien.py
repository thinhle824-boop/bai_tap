class Sach:
    def __init__(self, ma_sach, ten_sach, tac_gia, trang_thai=True):
        self.ma_sach = ma_sach
        self.ten_sach = ten_sach
        self.tac_gia = tac_gia
        self.trang_thai = trang_thai

    def hien_thi_chi_tiet(self):
        trang_thai_muon = "Còn sách" if self.trang_thai else "Đã mượn"
        print(f"Mã sách: {self.ma_sach}")
        print(f"Tên sách: {self.ten_sach}")
        print(f"Tác giả: {self.tac_gia}")
        print(f"Trạng thái: {trang_thai_muon}")
        print("-" * 20)

class Thuvien:
    def __init__(self):
        self.danh_sach_sach = []

    def them_sach(self, sach):
        self.danh_sach_sach.append(sach)
        print("Thêm sách thành công")

    def hien_thi_tat_ca(self):
        if not self.danh_sach_sach:
            print("Thư viện trống.")
        else:
            for sach in self.danh_sach_sach:
                sach.hien_thi_chi_tiet()
    
    def tim_sach_theo_ten(self, ten):
        found = False
        for sach in self.danh_sach_sach:
            if ten.lower() in sach.ten_sach.lower():
                sach.hien_thi_chi_tiet()
                found = True
        if not found:
            print("Không tìm thấy sách khớp với tên.")

    def cho_muon_sach(self, ma_sach):
        for sach in self.danh_sach_sach:
            if sach.ma_sach == ma_sach:
                if sach.trang_thai:
                    sach.trang_thai = False
                    print("Đã mượn được sách")
                else:
                    print("Sách này đã được mượn rồi")
                return # Thoát hàm ngay khi tìm thấy
        print("Không tìm thấy mã sách này")

    def tra_sach(self, ma_sach):
        for sach in self.danh_sach_sach:
            if sach.ma_sach == ma_sach:
                sach.trang_thai = True
                print("Trả sách thành công")
                return # Thoát hàm ngay khi tìm thấy
        print("Không tìm thấy mã sách này")