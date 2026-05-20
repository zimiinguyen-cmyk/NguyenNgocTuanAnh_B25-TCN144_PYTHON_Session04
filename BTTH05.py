total_revenue = 0
invoice_count = 0
large_invoice_count = 0

while True:
    invoice = int(input(f"Khách hàng {invoice_count + 1} - Nhập giá trị hóa đơn: "))

    total_revenue += invoice

    invoice_count += 1

    if invoice >= 1000000:
        large_invoice_count += 1

    choice = input("Có muốn nhập tiếp không? (C/K): ")

    if choice.lower() == "k":
        break

if invoice_count > 0:
    large_invoice_percent = (large_invoice_count / invoice_count) * 100
else:
    large_invoice_percent = 0

print("--- BAO CAO DOANH THU CUOI NGAY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {invoice_count} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue} VND.")
print(f"Số hóa đơn lớn (≥ 1,000,000 VND): {large_invoice_count} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {large_invoice_percent}% trên tổng số đơn hàng.")