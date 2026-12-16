
data = [15, -2, 0, "Loi mang", 42, "Timeout", 8]

# tao danh sach moi 
so_duong = []

# Duyet tung phan tu trong danh sach

for x in data:
    if type(x) == int and x > 0:
        so_duong.append(x)

# In ket qua

print("Danh sach so duong:", so_duong)
