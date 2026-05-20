total = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total >= 500000:
    discount = total * 0.1
else:
    discount = 0

final_price = total - discount

print("HOA DON THANH TOAN RIKKEI STORE")
print(f"Số tiền được giảm giá: {int(discount)} VND")
print(f"Tổng tiền khách phải trả: {int(final_price)} VND")