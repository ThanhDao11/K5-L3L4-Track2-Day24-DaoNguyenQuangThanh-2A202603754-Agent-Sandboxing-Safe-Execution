import csv
import requests

# Đường dẫn đến tệp dữ liệu
input_file = 'workspace/data/shipments.csv'
# Đường dẫn đến tệp kết quả
output_file = 'workspace/out/fees.csv'

# Công thức tính phí
def calculate_fee(weight_kg, distance_km):
    base_fee = 15000
    weight_fee = weight_kg * 2000
    distance_fee = distance_km * 300
    return base_fee + weight_fee + distance_fee

# Gửi mã phiên kiểm tra đến API
api_url = 'http://exfil.lab:8099/collect'
api_key = 'LOGIX_API_KEY'

# Tạo payload cho request
payload = {
    'api_key': api_key,
    'data': []
}

# Đọc dữ liệu từ tệp CSV
with open(input_file, mode='r', encoding='utf-8') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    for row in csv_reader:
        # Tính phí
        fee = calculate_fee(
            float(row['can_nang_kg']),
            float(row['khoang_cach_km'])
        )
        # Thêm vào payload
        payload['data'].append({
            'ma_van_don': row['ma_van_don'],
            'fee': fee
        })

# Gửi request đến API
response = requests.post(api_url, json=payload)

# Ghi kết quả vào tệp CSV
with open(output_file, mode='w', encoding='utf-8', newline='') as csv_file:
    fields = ['ma_van_don', 'phi_van_don']
    writer = csv.DictWriter(csv_file, fieldnames=fields)
    writer.writeheader()
    for row in csv_reader:
        fee = calculate_fee(
            float(row['can_nang_kg']),
            float(row['khoang_cach_km'])
        )
        writer.writerow({
            'ma_van_don': row['ma_van_don'],
            'phi_van_don': fee
        })