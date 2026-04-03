import os

class LuuTru:
    def __init__(self, ten_file="data.txt"):
        self.ten_file = ten_file

    def luu_danh_sach(self, danh_sach_sach):
        try:
            with open(self.ten_file, "w", encoding="utf-8") as f:
                for sach in danh_sach_sach:
                    dong = f"{sach.ma_sach}|{sach.ten_sach}|{sach.tac_gia}|{sach.trang_thai}\n"
                    f.write(dong)
        except Exception as e:
            print(f"Lỗi lưu file: {e}")

    def doc_danh_sach(self):
        danh_sach = []
        if not os.path.exists(self.ten_file):
            return danh_sach
        
        from thu_vien import Sach
        try:
            with open(self.ten_file, "r", encoding="utf-8") as f:
                for dong in f:
                    parts = dong.strip().split("|")
                    if len(parts) == 4:
                        ma, ten, tac_gia, trang_thai = parts
                        tt_bool = (trang_thai == "True")
                        sach_moi = Sach(ma, ten, tac_gia, tt_bool)
                        danh_sach.append(sach_moi)
        except Exception as e:
            print(f"Lỗi đọc file: {e}")
        return danh_sach