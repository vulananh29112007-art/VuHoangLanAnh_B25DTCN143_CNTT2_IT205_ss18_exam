list_player = [
    {"id_player": "CT007", "name": "Nguyen Quang Hai", "match": 10, "goals": 5, "dkt": 4}
]

def calc_score(player):
    score = ( int(player["match"]) * 1) + ( int(player["goals"]) * 3) + (int(player["dkt"]) * 2)
    return score

def ranking(player):
    if calc_score(player) >= 50:
        return "Ngôi sao đẳng cấp"
    elif calc_score(player) >= 30:
        return "Trụ cột đội bóng"
    elif calc_score(player) >= 15:
        return "Dự bị chiến lược"
    else:
        return "Cần thanh lý / Cho mượn"
    
def display_players(players):
    if len(players) == 0:
        print("Danh sách cầu thủ đang trống")
    else:
        for player in players:
            print(f"Mã CT: {player["id_player"]} | Họ và tên cầu thủ: {player["name"]} | Số trận thi đấu: {player["match"]} | Số bàn thắng ghi được: {player["goals"]} | Số đường kiến tạo: {player["dkt"]} | Điểm hiệu suất: {calc_score(player)} | Phân loại phong độ: {ranking(player)}")

def validate_id(input_id):
    if input_id == "":
        print("Không được để trống")
        return False
    return True
def duplicate_id(players, input_id):
    for i, v in enumerate(players):
        if v["id_player"] == input_id:
            return v
    return -1
        
def add_player(players):
    while True:
        add_id = input("Nhập mã CT: ").strip().upper()
        if validate_id(add_id) == False:
            continue
        if duplicate_id(players, add_id) != -1:
            print("Mã CT đã tồn tại")
            continue
        break
    
    while True:
        add_name = input("Nhap ten cau thu: ")
        if validate_id(add_name) == False:
            continue
        break
    while True:
        add_match = input("Nhập số trận đấu: ")
        if validate_id(add_match) == False:
            continue
        if not add_match.isdigit():
            print("So tran dau phai la so")
            continue
        add_match = int(add_match)
        break
    while True:
        add_goals = input("Nhập số bàn thắng: ")
        if validate_id(add_goals) == False:
            continue
        if not add_goals.isdigit():
            print("So ban thang phai la so")
            continue
        add_goals = int(add_goals)
        break
    while True:
        add_dkt = input("Nhập số đường kiến tạo: ")
        if validate_id(add_dkt) == False:
            continue
        if not add_dkt.isdigit():
            print("So duong kien tao phai la so")
            continue
        add_dkt = int(add_dkt)
        break
    new_player = {
        "id_player": add_id, 
        "name": add_name, 
        "match": add_match, 
        "goals": add_goals, 
        "dkt": add_dkt
    }
    players.append(new_player)
    print(f"Thêm CT {add_name} thành công")


def input_digit(input_value):
    if not input_value.isdigit():
        print("Giá trị nhập phải là số")
        return False
    
    
    return True
    

def update_player(players):
    while True:
        update_id = input("Nhập mã CT: ").strip().upper()
        if validate_id(update_id) == False:
            continue
        if duplicate_id(players, update_id) == -1:
            print("Mã CT chưa tồn tại")
            continue
        break
    while True:
        update_match = input("Nhập số trận cần cập nhật: ")
        if not validate_id(update_match) :
            print("Không được để trống")
            continue
        if not input_digit(update_match) :
            continue
        
        break
    while True:
        update_goal = input("Nhập bàn thắng cần cập nhật: ")
        if not validate_id(update_goal):
            print("Không được để trống")
            continue
        if not input_digit(update_goal):
            continue
        break
    while True:
        update_dkt = input("Nhập đường kiến tạo cần cập nhật: ")
        if not validate_id(update_dkt):
            print("Không được để trống")
            continue
        if not input_digit(update_dkt):
            continue
        break
    value = duplicate_id(players, update_id)
    value["match"] = int(update_match)
    value["goals"] = int(update_goal)
    value["dkt"] = int(update_dkt)
    print("Cập nhật thành công")

def del_player(players):
    while True:
        del_id = input("Nhập mã CT: ").strip().upper()
        if validate_id(del_id) == False:
            continue
        if duplicate_id(players, del_id) == -1:
            print("Mã CT chưa tồn tại")
            continue
        if validate_id(del_id) == True:
            if duplicate_id(players, del_id) != -1:
                option = input("Bạn có chắc chắn muốn xóa CT khỏi danh sách (Y/N): ").strip().upper()
                if not (option == "Y" or option =="N"):
                    print("Không hợp lệ")
                else:
                    if option == "Y":
                        value = duplicate_id(players, del_id)
                        players.remove(value)
                        print("Xóa CT thành công")
                        break
                    if option == "N":
                        print("Hủy xóa thành công")
                        break
        
def search_player(players):
    while True:
        sea_id = input("Nhập mã CT: ").strip().upper()
        if validate_id(sea_id) == False:
            continue
        if duplicate_id(players, sea_id) == -1:
            print("Mã CT chưa tồn tại")
            continue
        if validate_id(sea_id) == True:
            if duplicate_id(players, sea_id) != -1:
                value = duplicate_id(players, sea_id)
                print(f"Mã CT: {value["id_player"]} | Họ và tên cầu thủ: {value["name"]} | Số trận thi đấu: {value["match"]} | Số bàn thắng ghi được: {value["goals"]} | Số đường kiến tạo: {value["dkt"]} | Điểm hiệu suất: {calc_score(value)} | Phân loại phong độ: {ranking(value)}")
                break
    
def ranking_players(players):
    rank_ns = 0
    rank_tc = 0
    rank_db = 0
    rank_ctl = 0

    for v in players:
        if calc_score(v) >= 50:
            rank_ns += 1
        elif calc_score(v) >= 30:
            rank_tc += 1
        elif calc_score(v) >= 15:
            rank_db += 1
        else:
            rank_ctl += 1

    print(
        f"""
        THỐNG KÊ
        Ngôi sao: {rank_ns}
        Trụ cột: {rank_tc}
        Dự bị: {rank_db}
        Cần thanh lí: {rank_ctl}
        """
    )
while True:
    print(
    """
    MENU
    1. Hiển thị danh sách cầu thủ
    2. Tiếp nhận cầu thủ mới
    3. Cập nhật thông tin và chỉ số
    4. Xóa cầu thủ( thanh lí hợp đồng)
    5. Tìm kiếm cầu thủ
    6. Thống kê phân loại phong độ
    7. Thoát chương trình
    """
    )
    
    choice = input("Nhập lựa chọn của bạn: ")
    if not choice.isdigit():
        print("lựa chọn phải là số")
        continue

    choice = int(choice)

    match choice:
        case 1:
            display_players(list_player)
        case 2:
            add_player(list_player)
        case 3:
            update_player(list_player)
        case 4:
            del_player(list_player)
        case 5:
            search_player(list_player)
        case 6:
            ranking_players(list_player)
        case 7:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")