orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

# Bai 1:
total_revenue = 0
vip_count = 0
is_suspicious = False

max_order = orders[0]
min_order = orders[0]

for order in orders:
    total_revenue += order["price"]
    if order["price"] > 15000000:
        vip_count += 1
    if order["price"] > max_order["price"]:
        max_order = order
    if order["price"] < min_order["price"]:
        min_order = order
    if order["price"] > 50000000:
        is_suspicious = True
        suspicious_order = order

print(f"Tổng doanh thu: {total_revenue} VND")
print(f"Số đơn Vip: {vip_count} Đơn")
print(f"Đơn hàng giá trị THẤP NHẤT: " f"{min_order['id']} - {min_order['name']} ({min_order['price']:,} VND)")

if is_suspicious:
    print(f"CẢNH BÁO RỦI RO: Phát hiện đơn " f"{suspicious_order['id']} có giá trị {suspicious_order['price']:,} VND > 50tr")

print(f"KẾT LUẬN CẮM CỜ: is_suspicious = {is_suspicious}")

# Bai 2:

students = [
    {"id": "SV01", "name": "  Nguyen Van An  ", "email": " an.nguyen@rikkei.edu.vn ", "phone": " 0987654321 "},
    {"id": "SV02", "name": " Tran Thi Bich ", "email": " bich_gmail.com ", "phone": " 0912345678 "},
    {"id": "SV03", "name": " Le Hoang Cuong ", "email": " cuong@gmail.com ", "phone": " 09876abcde "},
    {"id": "SV04", "name": " Pham Minh Dung ", "email": " dung@gmail.com ", "phone": " 0355667788 "}
]


for student in students:
    name = student["name"].strip()
    email = student["email"].strip()
    phone = student["phone"].strip()

    if email.count("@") != 1:
        print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> KHONG HOP LE (Thieu @)")
        continue
    if not (email.endswith(".com") or email.endswith(".edu.vn")):
        print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> KHONG HOP LE (Sai duoi email)")
        continue

    if not phone.isdigit():
        print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT chua chu)")
        continue
    if len(phone) != 10:
        print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT khong du 10 so)")
        continue
    if not phone.startswith("0"):
        print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> KHONG HOP LE (SDT khong bat dau bang 0)")
        continue

    print(f"[{student['id']}] {name} | Email: {email} | SDT: {phone} -> HO SO HOP LE")