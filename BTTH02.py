total_revenue = 0
high_days = 0

for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))
    total_revenue = total_revenue + revenue
    if revenue >= 5000000:
        high_days += 1

print("--- BAO CAO DOANH THU TUAN RIKKEI STORE ---")
print(f'Tổng doanh thu cả tuần: {total_revenue} VND')
print(f'Doanh thu trung bình mỗi ngày: {total_revenue // 7} VND')
print(f'Số ngày đạt mục tiêu (≥ 5,000,000 VND): {high_days} ngày')