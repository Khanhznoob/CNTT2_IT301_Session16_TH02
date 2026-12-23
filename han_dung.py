"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    raw = str(text).strip()
    parts = raw.split("-")
    if len(parts) != 3 or len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    if not (parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
    if not (2020 <= year <= 2040 and 1 <= month <= 12 and 1 <= day <= 31):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    return raw


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    clean_code = str(code).strip().upper()
    if not clean_code:
        raise ValueError("Mã lô không được để trống")
    clean_drug = str(drug).strip()
    if not clean_drug:
        raise ValueError("Tên thuốc không được để trống")
    for lot in lots:
        if lot[0].strip().upper() == clean_code:
            raise ValueError(f"Mã lô đã có: {clean_code}")
    clean_date = check_date(date_text)
    lots.append([clean_code, clean_drug, clean_date])
    return clean_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    result = [lot[:] for lot in lots]
    n = len(result)
    for i in range(1, n):
        current = result[i]
        cur_date = current[2]
        cur_code = current[0]
        j = i - 1
        while j >= 0 and (result[j][2] > cur_date or (result[j][2] == cur_date and result[j][0] > cur_code)):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")
    min_idx = 0
    for idx in range(1, len(lots)):
        cur_date, cur_code = lots[idx][2], lots[idx][0]
        min_date, min_code = lots[min_idx][2], lots[min_idx][0]
        if cur_date < min_date or (cur_date == min_date and cur_code < min_code):
            min_idx = idx
    return lots.pop(min_idx)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    expired_lots = [lot[:] for lot in lots if lot[2] < today]
    return sort_by_expiry(expired_lots)