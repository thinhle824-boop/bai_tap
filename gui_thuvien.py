import tkinter as tk
from tkinter import messagebox, ttk
from thu_vien import Sach, Thuvien
from luu_tru import LuuTru

class ThuvienGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hệ thống Quản lý Thư viện - GUI Mode")
        self.root.geometry("700x500")

        # Khởi tạo logic và dữ liệu
        self.tv = Thuvien()
        self.kho = LuuTru("data.txt")
        self.tv.danh_sach_sach = self.kho.doc_danh_sach()

        # --- Giao diện (Widgets) ---
        self.setup_ui()
        self.cap_nhat_bang()

    def setup_ui(self):
        # Frame nhập liệu
        frame_input = tk.LabelFrame(self.root, text=" Nhập thông tin sách ", padx=10, pady=10)
        frame_input.pack(padx=10, pady=10, fill="x")

        tk.Label(frame_input, text="Mã sách:").grid(row=0, column=0, sticky="w")
        self.ent_ma = tk.Entry(frame_input)
        self.ent_ma.grid(row=0, column=1, padx=5, pady=2, sticky="we")

        tk.Label(frame_input, text="Tên sách:").grid(row=1, column=0, sticky="w")
        self.ent_ten = tk.Entry(frame_input)
        self.ent_ten.grid(row=1, column=1, padx=5, pady=2, sticky="we")

        tk.Label(frame_input, text="Tác giả:").grid(row=2, column=0, sticky="w")
        self.ent_tg = tk.Entry(frame_input)
        self.ent_tg.grid(row=2, column=1, padx=5, pady=2, sticky="we")

        btn_them = tk.Button(frame_input, text="Thêm Sách Mới", command=self.xu_ly_them, bg="#28a745", fg="white")
        btn_them.grid(row=3, column=0, columnspan=2, pady=10, sticky="we")

        # Bảng hiển thị
        self.tree = ttk.Treeview(self.root, columns=("Ma", "Ten", "TacGia", "TrangThai"), show="headings")
        self.tree.heading("Ma", text="Mã"); self.tree.heading("Ten", text="Tên Sách")
        self.tree.heading("TacGia", text="Tác Giả"); self.tree.heading("TrangThai", text="Trạng Thái")
        self.tree.pack(padx=10, pady=5, fill="both", expand=True)

        # Nút chức năng
        frame_btn = tk.Frame(self.root)
        frame_btn.pack(pady=10)
        tk.Button(frame_btn, text="Mượn Sách", width=15, command=self.xu_ly_muon).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Trả Sách", width=15, command=self.xu_ly_tra).pack(side="left", padx=5)

    def cap_nhat_bang(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for s in self.tv.danh_sach_sach:
            tt = "Còn sách" if s.trang_thai else "Đã mượn"
            self.tree.insert("", "end", values=(s.ma_sach, s.ten_sach, s.tac_gia, tt))

    def xu_ly_them(self):
        ma, ten, tg = self.ent_ma.get(), self.ent_ten.get(), self.ent_tg.get()
        if ma and ten:
            self.tv.them_sach(Sach(ma, ten, tg))
            self.kho.luu_danh_sach(self.tv.danh_sach_sach)
            self.cap_nhat_bang()
            self.ent_ma.delete(0, 'end'); self.ent_ten.delete(0, 'end'); self.ent_tg.delete(0, 'end')
        else: messagebox.showwarning("Lỗi", "Vui lòng nhập đủ thông tin!")

    def xu_ly_muon(self):
        selected = self.tree.selection()
        if selected:
            ma = self.tree.item(selected)["values"][0]
            self.tv.cho_muon_sach(ma)
            self.kho.luu_danh_sach(self.tv.danh_sach_sach)
            self.cap_nhat_bang()

    def xu_ly_tra(self):
        selected = self.tree.selection()
        if selected:
            ma = self.tree.item(selected)["values"][0]
            self.tv.tra_sach(ma)
            self.kho.luu_danh_sach(self.tv.danh_sach_sach)
            self.cap_nhat_bang()