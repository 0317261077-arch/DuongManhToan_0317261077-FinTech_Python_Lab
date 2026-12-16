
# CHƯƠNG TRÌNH TÍNH HÓA ĐƠN BÁN HÀNG

# 1. Nhập thông tin sản phẩm
product_name = input("Nhập tên sản phẩm: ")
quantity = int(input("Nhập số lượng: "))
unit_price = float(input("Nhập đơn giá: "))

# 2. Tính tổng tiền hàng
total = quantity * unit_price

# 3. Tính thuế VAT (8%)
vat = total * 0.08

# 4. Tính tổng thanh toán
payment = total + vat

# 5. In hóa đơn bán hàng
print("\n========== HÓA ĐƠN BÁN HÀNG ==========")
print(f"Tên sản phẩm: {product_name}")
print(f"Số lượng: {quantity}")
print(f"Đơn giá: {unit_price:,.0f} VND")
print("--------------------------------------")
print(f"Tổng tiền hàng: {total:,.0f} VND")
print(f"Thuế VAT (8%): {vat:,.0f} VND")
print("--------------------------------------")
print(f"TỔNG THANH TOÁN: {payment:,.0f} VND")
print("======================================")
