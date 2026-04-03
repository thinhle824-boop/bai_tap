import tkinter as tk
from gui_thuvien import ThuvienGUI

def start_app():
    # Khởi tạo cửa sổ chính của Tkinter
    root = tk.Tk()
    
    # Gọi class GUI từ file gui_thuvien.py
    app = ThuvienGUI(root)
    
    # Duy trì cửa sổ
    root.mainloop()

if __name__ == "__main__":
    print("Đang khởi động giao diện quản lý thư viện...")
    start_app()