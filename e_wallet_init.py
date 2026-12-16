# 1. Nhập thông tin khách hàng
full_name = input("Nhập họ tên khách hàng: ")
phone = input("Nhập số điện thoại: ")
cccd = input("Nhập số CCCD: ")
deposit = int(input("Nhập số tiền nạp ban đầu (VND): "))

# 2. Khai báo phí mở ví
opening_fee = 50000

# 3. Tính số dư khả dụng
available_balance = deposit - opening_fee

# 4. In biên lai khởi tạo ví
print("\n========== BIÊN LAI MỞ VÍ ==========")

# In họ tên viết hoa toàn bộ
print("Họ tên khách hàng:", full_name.upper())

# In 4 số cuối CCCD
print("4 số cuối CCCD:", cccd[-4:])

# In số tiền nạp
print("Số tiền nạp:", format(deposit, ","), "VND")

# In phí mở ví
print("Phí mở ví:", format(opening_fee, ","), "VND")

# In số dư khả dụng
print("Số dư khả dụng:", format(available_balance, ","), "VND")

print("===================================")
