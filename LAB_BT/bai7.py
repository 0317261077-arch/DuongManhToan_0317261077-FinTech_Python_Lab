
# Dictionary danh mục đầu tư
portfolio = {
    "FPT": 2000,
    "MWG": 3500,
    "HPG": 10000
}

# Dictionary giá thị trường
market_prices = {
    "FPT": 135000,
    "MWG": 52000,
    "HPG": 28500
}

# Khởi tạo biến tổng giá trị danh mục
total_value = 0

# Khởi tạo biến tìm cổ phiếu có giá trị lớn nhất
max_stock = ""
max_value = 0

# Duyệt qua từng mã cổ phiếu
for stock in portfolio:

    # Tính giá trị của từng mã cổ phiếu
    value = portfolio[stock] * market_prices[stock]

    # Cộng vào tổng giá trị danh mục
    total_value += value

    # Tìm mã cổ phiếu có giá trị lớn nhất
    if value > max_value:
        max_value = value
        max_stock = stock

# In kết quả
print("===== KẾT QUẢ DANH MỤC ĐẦU TƯ =====")

print("Tổng giá trị danh mục:",
      format(total_value, ","), "VND")

print("Mã cổ phiếu có giá trị lớn nhất:", max_stock)

print("Giá trị tương ứng:",
      format(max_value, ","), "VND")
