"""Nghiệp vụ xếp thứ tự và quản lý lên máy bay Vietjet Boarding CLI."""

import re

NHOM_HOP_LE = ("Hỗ trợ đặc biệt", "SkyBoss", "Thường")
NHOM_UU_TIEN = {
    "Hỗ trợ đặc biệt": 0,
    "SkyBoss": 1,
    "Thường": 2,
}
COT_UU_TIEN = {
    "A": 0,
    "B": 1,
    "C": 2,
    "D": 3,
    "E": 4,
    "F": 5,
}

MA_VE_PATTERN = re.compile(r"^VJ\d{4}$")
GHE_PATTERN = re.compile(r"^([1-9]|[1-3]\d|40)([A-F])$")


def make_passengers():
    """Có sẵn: trả về 6 hành khách mẫu [mã vé, nhóm, ghế]."""
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"],
    ]


def chuan_hoa_ma_ve(ma_ve):
    """Chuẩn hóa mã vé về dạng VJxxxx hoặc trả về None nếu sai."""
    if not isinstance(ma_ve, str):
        return None
    gia_tri = ma_ve.strip().upper()
    if MA_VE_PATTERN.match(gia_tri):
        return gia_tri
    return None


def chuan_hoa_nhom(nhom):
    """Chuẩn hóa tên nhóm không phân biệt hoa/thường hoặc trả về None."""
    if not isinstance(nhom, str):
        return None
    gia_tri = " ".join(nhom.strip().split()).lower()
    mapping = {
        "hỗ trợ đặc biệt": "Hỗ trợ đặc biệt",
        "skyboss": "SkyBoss",
        "thường": "Thường",
    }
    return mapping.get(gia_tri)


def chuan_hoa_ghe(ghe):
    """Chuẩn hóa ghế 1-40 và A-F (vd: 31F) hoặc trả về None."""
    if not isinstance(ghe, str):
        return None
    gia_tri = ghe.strip().upper()
    match = GHE_PATTERN.match(gia_tri)
    if not match:
        return None
    return gia_tri


def khoa_xep_hang(hanh_khach):
    """Khóa 3 tiêu chí: nhóm tăng dần, hàng giảm dần, chữ ghế tăng dần."""
    _, nhom, ghe = hanh_khach
    nhom_chuan = chuan_hoa_nhom(nhom)
    ghe_chuan = chuan_hoa_ghe(ghe)
    match = GHE_PATTERN.match(ghe_chuan)
    so_hang = int(match.group(1))
    cot = match.group(2)
    return (NHOM_UU_TIEN[nhom_chuan], -so_hang, COT_UU_TIEN[cot])


def sap_xep_insertion_sort(danh_sach):
    """Sắp xếp bản chép bằng Insertion sort (không dùng sort/sorted)."""
    ban_chep = [list(khach) for khach in danh_sach]
    for i in range(1, len(ban_chep)):
        hien_tai = ban_chep[i]
        khoa_hien_tai = khoa_xep_hang(hien_tai)
        j = i - 1
        while j >= 0 and khoa_xep_hang(ban_chep[j]) > khoa_hien_tai:
            ban_chep[j + 1] = ban_chep[j]
            j -= 1
        ban_chep[j + 1] = hien_tai
    return ban_chep


def xem_thu_tu(danh_sach):
    """Trả về danh sách hành khách đã xếp thứ tự trên bản chép."""
    return sap_xep_insertion_sort(danh_sach)


def check_in(danh_sach, ma_ve, nhom, ghe):
    """Kiểm tra và thêm hành khách. Trả về (ok, thong_bao)."""
    ma_chuan = chuan_hoa_ma_ve(ma_ve)
    if ma_chuan is None:
        return False, "Mã vé phải có dạng VJ và 4 chữ số"

    for khach in danh_sach:
        if chuan_hoa_ma_ve(khach[0]) == ma_chuan:
            return False, f"Hành khách đã check-in: {ma_chuan}"

    nhom_chuan = chuan_hoa_nhom(nhom)
    if nhom_chuan is None:
        return False, "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"

    ghe_chuan = chuan_hoa_ghe(ghe)
    if ghe_chuan is None:
        return False, "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"

    for khach in danh_sach:
        if chuan_hoa_ghe(khach[2]) == ghe_chuan:
            return False, f"Ghế {ghe_chuan} đã có người"

    danh_sach.append([ma_chuan, nhom_chuan, ghe_chuan])
    return True, f"Đã check-in {ma_chuan}"


def moi_len_may_bay(danh_sach, so_luong_text):
    """Mời k khách đầu danh sách, xóa khỏi danh sách chờ. Trả về (ok, thong_bao, ds_moi)."""
    tong_cho = len(danh_sach)
    if tong_cho == 0:
        return False, "Không còn khách chờ", []

    if isinstance(so_luong_text, bool):
        return False, f"Số khách phải từ 1 đến {tong_cho}", []

    if isinstance(so_luong_text, int):
        k = so_luong_text
    else:
        chuoi = str(so_luong_text).strip()
        if not chuoi.isdigit():
            return False, f"Số khách phải từ 1 đến {tong_cho}", []
        k = int(chuoi)

    if k < 1 or k > tong_cho:
        return False, f"Số khách phải từ 1 đến {tong_cho}", []

    da_xep = sap_xep_insertion_sort(danh_sach)
    duoc_moi = da_xep[:k]
    con_lai = da_xep[k:]

    ma_duoc_moi = ", ".join(khach[0] for khach in duoc_moi)
    return True, f"Mời lên máy bay: {ma_duoc_moi}", con_lai
