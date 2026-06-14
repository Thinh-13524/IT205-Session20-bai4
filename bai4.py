# Phân tích thiết kế
# Refactoring Plan
# Đặt tên biến và hàm theo snake_case
# Mỗi hàm chỉ thực hiện một nhiệm vụ (Single Responsibility)
# Viết Docstring cho tất cả hàm
# Dùng try-except để xử lý lỗi nhập liệu
# Tách các hàm phụ trợ để tái sử dụng
# Logging Strategy
# File log:
# roster_app.log
# Format:
# [Thời gian] - [Level] - [Message]
# Cấu hình:
# logging.basicConfig(
#     filename="roster_app.log",
#     level=logging.INFO,
#     format="[%(asctime)s] - [%(levelname)s] - %(message)s"
# )
# Phân tích hàm update_player_status(roster)
# Input:
# roster
# Danh sách tuyển thủ
# Output:
# Cập nhật lương hoặc trạng thái tuyển thủ
# Exceptions:
# ValueError: nhập lương không phải số
# Lương ≤ 0
# Không tìm thấy mã tuyển thủ
# Pseudocode:
# Nhập player_id
# Tìm tuyển thủ
# Nếu không tồn tại:
# thông báo lỗi
# ghi log
# return
# Hiển thị thông tin
# Cho chọn:
# 1. Cập nhật lương
# 2. Cập nhật trạng thái
# Nếu chọn 1:
# nhập lương mới
# kiểm tra hợp lệ
# cập nhật
# Nếu chọn 2:
# chọn Active hoặc Benched
# cập nhật
# Ghi log thành công

# test_roster.py
import unittest
from main import calculate_actual_pay

class TestPayroll(unittest.TestCase):
    def test_active_player(self):
        player = {
            "salary": 5000.0,
            "status": "Active"
        }
        self.assertEqual(
            calculate_actual_pay(player),
            5000.0
        )
    def test_benched_player(self):
        player = {
            "salary": 6000.0,
            "status": "Benched"
        }
        self.assertEqual(
            calculate_actual_pay(player),
            3000.0
        )

if __name__ == "__main__":
    unittest.main()

# Hàm cần test trong main.py
def calculate_actual_pay(player):
    if player["status"] == "Benched":
        return player["salary"] * 0.5
    return player["salary"]