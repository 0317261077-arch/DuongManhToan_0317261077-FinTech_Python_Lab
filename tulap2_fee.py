# Tao Tuple chua cac muc chi chuyen tien
phi_chuyen_tien = (5500, 11000, 22000)


# Nhap so tien can chuyen
so_tien = int(input("Nhập số tiền cần chuyển: "))


# Xac dinh phi chuyen tien
if so_tien < 500000:
    phi = phi_chuyen_tien[0]
elif so_tien <= 2000000:
    phi = phi_chuyen_tien[1]
else:
    phi = phi_chuyen_tien[2]

# Tinh tong tien bi tru
tong_tien = so_tien + phi

# In ket qua

print("Phi chuyen tien:", phi, "VNĐ")

print("Tong co tien bi tru trong tai khoan:", tong_tien, "VNĐ")
