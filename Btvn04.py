import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="roster_app.log"
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]

def find_player_by_id(players_list: list, player_id: str) -> int:
    for i, player in enumerate(players_list):
        if player.get("player_id", "").strip().upper() == player_id.strip().upper():
            return i
    return -1

def calculate_actual_pay(player_dict: dict) -> float:
    status = player_dict.get("status", "Unknown")
    salary = player_dict["salary"]
    if status == "Active":
        return float(salary)
    elif status == "Benched":
        return float(salary * 0.5)
    return float(salary)

def display_roster(roster_list: list) -> None:
    if len(roster_list) == 0:
        print("\nĐội hình hiện đang trống.")
        return

    logging.info("Coach viewed the team roster.")
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    
    for player in roster_list:
        p_id = player.get("player_id", "Unknown")
        name = player.get("name", "Unknown")
        role = player.get("role", "Unknown")
        salary = player.get("salary", 0.0)
        
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"
            
        if status == "Benched":
            name_display = f"{name} [DỰ BỊ]"
        else:
            name_display = name
            
        print(f"{p_id:<8} | {name_display:<20} | {role:<15} | {salary:<12,.1f} | {status}")

def sign_player(roster_list: list) -> None:
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    p_id_input = input("Nhập mã tuyển thủ: ").strip().upper()
    idx = find_player_by_id(roster_list, p_id_input)
    
    if idx != -1:
        print(f"\nLỗi: Mã tuyển thủ {p_id_input} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {p_id_input}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    while True:
        try:
            salary_str = input("Nhập mức lương hàng tháng: ")
            salary = float(salary_str)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": p_id_input,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list: list) -> None:
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    p_id_input = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    idx = find_player_by_id(roster_list, p_id_input)
    
    if idx == -1:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {p_id_input}.")
        logging.warning(f"Failed to update player - Player ID {p_id_input} not found")
        return

    player = roster_list[idx]
    print(f"\nTuyển thủ: {player.get('name')}")
    print(f"Vị trí: {player.get('role')}")
    print(f"Lương hiện tại: {player.get('salary'):,.1f}")
    print(f"Trạng thái hiện tại: {player.get('status')}")
    
    print("\nBạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    if choice == "1":
        while True:
            try:
                salary_str = input("Nhập mức lương mới: ")
                new_salary = float(salary_str)
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                break
            except ValueError:
                print("Lương phải là số. Vui lòng nhập lại.")
                
        old_salary = player.get("salary")
        player["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {p_id_input}.")
        logging.info(f"Updated player {p_id_input} salary from {old_salary} to {new_salary}")
        
    elif choice == "2":
        print("\nChọn trạng thái mới:\n1. Active\n2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        if status_choice == "1":
            new_status = "Active"
        elif status_choice == "2":
            new_status = "Benched"
        else:
            print("Lựa chọn không hợp lệ.")
            return
            
        player["status"] = new_status
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {p_id_input}.")
        logging.info(f"Updated player {p_id_input} status to {new_status}")

def generate_payroll_report(roster_list: list) -> None:
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)
    
    total_payroll = 0.0
    try:
        for player in roster_list:
            p_id = player.get("player_id", "Unknown")
            name = player.get("name", "Unknown")
            status = player.get("status", "Unknown")
            orig_salary = player["salary"]
            
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            
            print(f"{p_id:<8} | {name:<15} | {status:<10} | {orig_salary:<12,.1f} | {actual_pay:,.1f}")
            
        print("-" * 80)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")
    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 80)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(f"Missing key while generating payroll report: {str(e)}")

while True:
    select = input("""
===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
================================================== 
Chọn chức năng (1-5): """).strip()
    
    match select:
        case "1":
            display_roster(roster)
        case "2":
            sign_player(roster)
        case "3":
            update_player_status(roster)
        case "4":
            generate_payroll_report(roster)
        case "5":
            print("Đóng hệ thống Quản lý Đội hình Rikkei Esports.")
            logging.info("Hệ thống đóng")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")