
atm_db = {
    "112233": {"pin": "1234", "balance": 5000000},
    "998877": {"pin": "0000", "balance": 150000}
}

# 1. Nhập số tài khoản và mã PIN
print("===== CHƯƠNG TRÌNH MÔ PHỎNG ATM =====")

account = input("Nhập số tài khoản: ")
pin = input("Nhập mã PIN: ")

# 2. Kiểm tra tài khoản và mã PIN
if account not in atm_db:
    print("Lỗi: Số tài khoản không tồn tại!")

elif pin != atm_db[account]["pin"]:
    print("Lỗi: Mã PIN không chính xác!")

else:
    print("\nĐăng nhập thành công!")
    print("Số dư hiện tại:", format(atm_db[account]["balance"], ","), "VND")

    # 3. Nhập số tiền cần rút
    amount = int(input("\nNhập số tiền cần rút: "))

    # 4. Kiểm tra điều kiện rút tiền
    if amount <= 0:
        print("Lỗi: Số tiền rút phải lớn hơn 0!")

    elif amount % 50000 != 0:
        print("Lỗi: Số tiền rút phải là bội số của 50.000!")

    elif amount > atm_db[account]["balance"]:
        print("Lỗi: Số dư không đủ để thực hiện giao dịch!")

    else:
        # 5. Trừ tiền trong tài khoản
        atm_db[account]["balance"] -= amount

        # In biên lai
        print("\n========== BIÊN LAI ATM ==========")
        print("Số tài khoản:", account)
        print("Số tiền đã rút:", format(amount, ","), "VND")
        print("Số dư mới:", format(atm_db[account]["balance"], ","), "VND")
        print("Giao dịch thành công!")
        print("==================================")
