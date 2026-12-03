import tkinter as tk
from tkinter import messagebox


def tinh_tien():
    ten_khach = entry_ten.get().strip()
    if not ten_khach:
        messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập Tên khách!")
        return

    size = var_size.get()
    tong_tien = 0
    mon_them = []

    # Cộng tiền món thêm nếu được tích chọn
    if var_xuc_xich.get():
        tong_tien += 5000
        mon_them.append("Xúc xích (5k)")

    if var_nem_chua.get():
        tong_tien += 10000
        mon_them.append("Nem chua (10k)")

    ds_mon = ", ".join(mon_them) if mon_them else "Không có"

    ket_qua = (
        f"Khách hàng: {ten_khach}\n"
        f"Size: {size}\n"
        f"Món thêm: {ds_mon}\n"
        f"Tổng tiền: {tong_tien:,}đ"
    )
    lbl_ket_qua.config(text=ket_qua)


# Khởi tạo cửa sổ chính
root = tk.Tk()
root.title("Đặt hàng")
root.geometry("340x320")
root.padx = 15

frame = tk.Frame(root, padx=20, pady=15)
frame.pack(fill="both", expand=True)

# 1. Tên khách
tk.Label(frame, text="Tên khách:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=(0, 10)
)
entry_ten = tk.Entry(frame, font=("Arial", 11), width=20)
entry_ten.grid(row=0, column=1, sticky="w", pady=(0, 10), padx=(8, 0))

# 2. RadioButton chọn size (M / L)
var_size = tk.StringVar(value=" ")
tk.Radiobutton(
    frame, text="size M", variable=var_size, value="size M", font=("Arial", 11)
).grid()
tk.Radiobutton(
    frame, text="size L", variable=var_size, value="size L", font=("Arial", 11)
).grid(row=2, column=1, sticky="w", pady=2)

# 3. CheckButton chọn món thêm
var_xuc_xich = tk.BooleanVar(value=False)
var_nem_chua = tk.BooleanVar(value=False)

tk.Checkbutton(
    frame, text="Xúc xích (5k)", variable=var_xuc_xich, font=("Arial", 11)
).grid(row=3, column=1, sticky="w", pady=(8, 2))
tk.Checkbutton(
    frame, text="Nem chua (10k)", variable=var_nem_chua, font=("Arial", 11)
).grid(row=4, column=1, sticky="w", pady=2)

lbl_ket_qua = tk.Label(
    frame, text="", font=("Arial", 10), justify="left", fg="#1a1a1a"
)
lbl_ket_qua.grid(row=6, column=0, columnspan=2, sticky="w", pady=(5, 0))

root.mainloop()