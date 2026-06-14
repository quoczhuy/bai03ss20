import logging
import sys

# Cấu hình Logging
logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

matches = [
    {"match_id": "M01", "team_a": "T1", "team_b": "GenG", "score_a": 2, "score_b": 1, "status": "Completed"},
    {"match_id": "M02", "team_a": "JDG", "team_b": "BLG", "score_a": 0, "score_b": 0, "status": "Pending"}
]

def display_matches(match_list):
    """Hiển thị danh sách trận đấu."""
    logging.info("User viewed the match list.")
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)
    for m in match_list:
        score = f"{m.get('score_a', 0)}-{m.get('score_b', 0)}"
        print(f"{m['match_id']:<10} | {m['team_a']:<15} | {m['team_b']:<15} | {score:<7} | {m['status']}")

def add_match(match_list):
    """Thêm trận đấu mới."""
    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        logging.warning("User tried to add a match with empty match ID.")
        print("Mã trận đấu không được để trống.")
        return
    if any(m['match_id'] == match_id for m in match_list):
        logging.warning(f"Match ID {match_id} already exists.")
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        return
    
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    if not team_a or not team_b:
        logging.warning("User tried to add a match with empty team name.")
        print("Tên đội không được để trống.")
        return
    
    new_match = {"match_id": match_id, "team_a": team_a, "team_b": team_b, "score_a": 0, "score_b": 0, "status": "Pending"}
    match_list.append(new_match)
    logging.info(f"Match {match_id} added successfully")
    print(f"Thành công: Đã thêm trận đấu {match_id}.")

def update_score(match_list):
    """Cập nhật tỷ số trận đấu."""
    m_id = input("Nhập mã trận đấu cần cập nhật: ")
    match = next((m for m in match_list if m['match_id'] == m_id), None)
    if not match:
        logging.warning(f"User tried to update non-existing match {m_id}")
        print(f"Không tìm thấy trận đấu mang mã {m_id}.")
        return

    print(f"\nTrận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")
    try:
        s_a = int(input("Nhập điểm Đội A: "))
        s_b = int(input("Nhập điểm Đội B: "))
        if s_a < 0 or s_b < 0:
            logging.error(f"Negative score input detected: {s_a if s_a < 0 else s_b}")
            print("Điểm số phải lớn hơn hoặc bằng 0.")
            return
        
        if s_a == 0 and s_b == 0:
            confirm = input("Tỷ số đang là 0-0. Trọng tài xác nhận hoàn thành? (y/n): ")
            match['status'] = "Completed" if confirm.lower() == 'y' else "Pending"
        else:
            match['status'] = "Completed"
            
        match['score_a'], match['score_b'] = s_a, s_b
        logging.info(f"Match {m_id} score updated successfully")
        print(f"Thành công: Đã cập nhật tỷ số trận đấu {m_id}.")
    except ValueError as e:
        logging.error(f"Invalid score input. Error: {e}")
        print("Điểm số phải là số nguyên. Vui lòng nhập lại.")

def determine_winner(match):
    """Xác định đội thắng cuộc."""
    try:
        if match['status'] == "Pending": return "Not Started"
        if match['score_a'] > match['score_b']: return match['team_a']
        if match['score_b'] > match['score_a']: return match['team_b']
        return "Draw"
    except KeyError as e:
        return "Error"

def generate_report(match_list):
    """Báo cáo thống kê giải đấu."""
    completed = [m for m in match_list if m.get('status') == 'Completed']
    if not completed:
        print("Chưa có trận đấu nào hoàn thành.")
    else:
        print("\n--- BÁO CÁO THỐNG KÊ ---")
        for m in completed:
            print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {determine_winner(m)}")
    print(f"Tổng số trận đã hoàn thành: {len(completed)}")
    logging.info("User generated tournament report.")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu\n2. Thêm trận đấu\n3. Cập nhật tỷ số\n4. Báo cáo\n5. Thoát")
        choice = input("Chọn chức năng (1-5): ")
        if choice == '1': display_matches(matches)
        elif choice == '2': add_match(matches)
        elif choice == '3': update_score(matches)
        elif choice == '4': generate_report(matches)
        elif choice == '5':
            logging.info("System closed.")
            sys.exit()
        else:
            logging.warning("Invalid menu choice selected")
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()

import unittest
from main import determine_winner

class TestTournament(unittest.TestCase):
    def test_team_a_wins(self):
        match = {"score_a": 2, "score_b": 0, "team_a": "T1", "team_b": "GenG", "status": "Completed"}
        self.assertEqual(determine_winner(match), "T1")

    def test_draw(self):
        match = {"score_a": 1, "score_b": 1, "team_a": "T1", "team_b": "GenG", "status": "Completed"}
        self.assertEqual(determine_winner(match), "Draw")

    def test_pending(self):
        match = {"status": "Pending"}
        self.assertEqual(determine_winner(match), "Not Started")

if __name__ == "__main__":
    unittest.main()