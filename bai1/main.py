from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta
from datetime import datetime

print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

# Tạo thư mục log an toàn
if create_log_dir("logs"):
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
else:
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thất bại.")

print("---------------------------------------------------------------------------")

shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542,
    "to_lat": 10.8231, "to_lon": 106.6297,
    "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"},

    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542,
    "to_lat": 16.0544, "to_lon": 108.2022,
    "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"},
]

for s in shipments:
    print(f"[CHUYẾN XE {s['id']}]")

    # 1. Tính khoảng cách bằng module mới
    distance = calculate_distance(
        s["from_lat"], s["from_lon"],
        s["to_lat"], s["to_lon"]
    )

    # 2. Tính ETA bằng module mới
    eta = predict_eta(s["depart"], distance)

    # 3. Deadline
    deadline = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")

    # 4. Đánh giá trạng thái
    if eta <= deadline:
        status = "🟢 AN TOÀN (Kịp tiến độ trước deadline)"
    else:
        status = f"🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline.time()})"

    print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
    print(f" + Thời gian khởi hành: {s['depart']}")
    print(f" + Dự kiến cập bến (ETA): {eta}")
    print(f" + Trạng thái: {status}\n")

print("========================================================")

# Tại sao việc lạm dụng from math import * lại được coi là một "Anti-pattern" (thực hành xấu) trong Python? 
# Hãy đề xuất cách import an toàn và tường minh hơn.
# tại vì nó import bừa bãi gây ô nhiễm bộ nhớ
# cách an toàn và tường minh hơn là import từng cái một

# Để biến một thư mục thông thường thành một Package trong Python, chúng ta cần tệp cấu hình đặc biệt nào? Vai trò của tệp đó là gì?
# Đó là tệp __init__.py
# Vai trò của tệp đó là để đánh dấu thư mục là một package và có thể chứa các cấu hình hoặc mã khởi tạo cho package đó

# Hãy vẽ sơ đồ cấu trúc cây thư mục (Folder Tree) sau khi bạn tối ưu hóa dự án thành các package utils, core, và tệp thực thi main.py.
