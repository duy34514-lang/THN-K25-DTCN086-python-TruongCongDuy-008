
def check_string(string):
    while True:
        string_out = input(f'{string} ').strip()
        if not string_out:
            print(f'{string} không hợp lệ, vui lòng nhập lại')
            continue
        return string_out


def check_int(string, left=None, right=None):
    while True:
        try:
            if left is None and right is None:
                return int(input(f'{string} '))

            if left is not None and right is not None:
                int_out = int(
                    input(f'{string} trong khoảng {left}-{right} '))
                if int_out < left or int_out > right:
                    print(
                        f'{string} trong khoảng {left}-{right}, nhập lại')
                    continue
                return int_out

            if left is None and right is not None:
                int_out = int(
                    input(f'{string} không được lớn hơn {right} '))
                if int_out > right:
                    print(
                        f'{string} không được lớn hơn {right}, nhập lại')
                    continue
                return int_out

            if left is not None and right is None:
                int_out = int(
                    input(f'{string} không được bé hơn {left} '))
                if int_out < left:
                    print(
                        f'{string} không được bé hơn {left}, nhập lại')
                    continue
                return int_out

        except ValueError:
            print('vui lòng nhập số')


def filter_object(list_object, key, value):

    new_object = []
    if not list_object:
        return []
    for i, item in enumerate(list_object):
        if item.get(key) == value:
            new_object.append(item)
    return new_object


def display(cars):
    print(f"{'mã số':<10}|{'Biển số/tên':<80}|{'(lit/100km)':<10}|{'tổng km':<10}|{'tổng lít':<10}|{'chênh lệch':<10}|{'trạng thái':<20}")
    for item in cars:
        print(f"{item['c_id']:<10}|{item['ip_name']:<80}|{item['l_km']:<10}|{item['total_km']:<10}|{item['total_l']:<10}|{item['chenh']:<10.2f}|{item['status']:<20}")


def status_car(chenh):
    if chenh < 0:
        return 'tiet kiem'
    elif chenh < 2:
        return 'tieu chuan'
    elif chenh < 8:
        return 'tieu hao cao'
    else:
        return 'qua tai'


def add_car(cars):
    new_id = check_string('nhập mã số xe mới').upper()
    # print(new_id)
    for item in cars:
        if item['c_id'] == new_id:
            print('bị trùng mã số xe')
            return cars
    new_name = check_string('nhập biển số xe và tên tài xế')
    new_dinhmuc = check_int('nhập định mức lý thuyết', 0)
    new_total_km = check_int('nhập số km ban đầu', 0)
    new_total_l = check_int('số nhiên liệu tiêu thụ ban đầu', 0)
    chenh = new_total_l - ((new_total_km * new_dinhmuc) / 100)
    print(chenh)
    new_status = status_car(chenh)

    cars.append({
        'c_id': new_id,
        'ip_name': new_name,
        'l_km': new_dinhmuc,
        'total_km': new_total_km,
        'total_l': new_total_l,
        'chenh': chenh,
        'status': new_status
    })

    return cars


def find(cars, key, seach):
    for i, item in enumerate(cars):
        if item[key] == seach:
            return i
    return -1


def delete_car(cars):
    seach = check_string('nhập mã số xe bạn muốn xóa').upper()
    flag = find(cars, 'c_id', seach)
    if flag == -1:
        print('không có xe cần xóa')
        return cars
    else:
        del cars[flag]
        print('xóa xe thành công')
        return cars


def update_car(cars):
    seach = check_string('nhập mã số xe bạn muốn cập nhật').upper()
    flag = find(cars, 'c_id', seach)
    if flag == -1:
        print('không có xe cần cập nhật')
        return cars
    choice = check_int(
        'bạn muốn cập nhật 1: định mức, 2: tổng số km di chuyển, 3: tổng nhiên liệu thực tế', 1, 3)
    match choice:
        case 1:
            cars[flag]['l_km'] = check_int('số định mức cập nhật', 0)
        case 2:
            cars[flag]['total_km'] = check_int('tổng km cập nhật', 0)
        case 3:
            cars[flag]['total_l'] = check_int('tổng lít cập nhật', 0)
    cars[flag]['chenh'] = cars[flag]['total_l'] - \
        ((cars[flag]['total_km'] * cars[flag]['l_km']) / 100)
    # print(chenh)
    cars[flag]['status'] = status_car(cars[flag]['chenh'])
    return cars


def thong_ke(cars):
    tk = filter_object(cars, 'status', 'tiet kiem')
    print(f'tong so xe tiet kiem la {len(tk)}')
    display(tk)
    tc = filter_object(cars, 'status', 'tieu chuan')
    print(f'tong so xe tiêu chuẩn la {len(tc)}')
    display(tc)
    thc = filter_object(cars, 'status', 'tieu hao cao')
    print(f'tong so xe tieu hao cao la {len(thc)}')
    display(thc)
    qt = filter_object(cars, 'status', 'qua tai')
    print(f'tong so xe quá tải la {len(qt)}')
    display(qt)


def seach_car(cars):
    choice = check_int('bạn muốn tìm theo 1: mã xe, 2: biển số/tên', 1, 2)
    match choice:
        case 1:
            seach = check_string('Nhập mã số xe bạn muốn tìm').upper()
            list_cars = filter_object(cars, 'c_id', seach)
            if not list_cars:
                print('không có xe bạn tìm')
                return
            display(list_cars)


def main():
    cars = [{
        'c_id': 'XE001',
        'ip_name': '29C-12345 (Tai A)',
        'l_km': 12,
        'total_km': 500,
        'total_l': 65,
        'chenh': 5.0,
        'status': 'tieu hao cao'
    }]
    while True:
        print('''
              1: hien thi danh sach doi
              2: bổ sung xe mới vào đội
              3: Cập nhật ký hành trình
              4: xóa xe khỏi đội quản lý
              5: tìm kiếm theo phương tiện
              6: thống kê hiệu suất hạm đội
              7: thoát chương trình
              ''')
        choice = check_int('chọn chức năng từ ', 1, 7)
        match choice:
            case 7:
                break
            case 1:
                display(cars)
            case 2:
                cars = add_car(cars)
            case 3:
                cars = update_car(cars)
            case 4:
                cars = delete_car(cars)
            case 5:
                seach_car(cars)
            case 6:
                thong_ke(cars)


main()
