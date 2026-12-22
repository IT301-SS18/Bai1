"""Kiểm thử tự động 4 mục cho Vietjet Boarding CLI."""

import subprocess
import sys

from len_may_bay import check_in, make_passengers, moi_len_may_bay, xem_thu_tu


def kiem_tra_1_xep_va_bat_bien():
    """Mục 1: Thứ tự 3 khóa, không sửa danh sách gốc."""
    goc = make_passengers()
    snapshot = [row[:] for row in goc]
    thu_tu = xem_thu_tu(goc)

    assert goc == snapshot, "Danh sách gốc bị thay đổi khi xem thứ tự"
    ket_qua = [(r[0], r[1], r[2]) for r in thu_tu]
    ky_vong = [
        ("VJ1004", "Hỗ trợ đặc biệt", "18B"),
        ("VJ1002", "SkyBoss", "2A"),
        ("VJ1006", "SkyBoss", "1C"),
        ("VJ1005", "Thường", "31A"),
        ("VJ1003", "Thường", "31F"),
        ("VJ1001", "Thường", "12C"),
    ]
    assert ket_qua == ky_vong, f"Sai thứ tự: {ket_qua}"


def kiem_tra_2_checkin_va_bay():
    """Mục 2: Chuẩn hóa chữ thường, trùng mã/ghế, sai định dạng."""
    ds = make_passengers()

    ok, msg = check_in(ds, "vj1007", "thường", "25d")
    assert ok and msg == "Đã check-in VJ1007"
    assert ds[-1] == ["VJ1007", "Thường", "25D"]

    ok, msg = check_in(ds, "VJ1008", "Thường", "31f")
    assert not ok and msg == "Ghế 31F đã có người"

    ok, msg = check_in(ds, "VJ1007", "Thường", "10A")
    assert not ok and msg == "Hành khách đã check-in: VJ1007"

    ok, msg = check_in(ds, "ABC", "Thường", "10A")
    assert not ok and msg == "Mã vé phải có dạng VJ và 4 chữ số"

    ok, msg = check_in(ds, "VJ1009", "VIP", "3A")
    assert not ok and msg == "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"

    ok, msg = check_in(ds, "VJ1009", "Thường", "99Z")
    assert not ok and msg == "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"


def kiem_tra_3_moi_khach():
    """Mục 3: Mời k khách, bẫy 0/quá số lượng/chữ, mời hết."""
    ds = make_passengers()

    ok, msg, _ = moi_len_may_bay(ds, "0")
    assert not ok and msg == "Số khách phải từ 1 đến 6"

    ok, msg, _ = moi_len_may_bay(ds, "abc")
    assert not ok and msg == "Số khách phải từ 1 đến 6"

    ok, msg, _ = moi_len_may_bay(ds, "7")
    assert not ok and msg == "Số khách phải từ 1 đến 6"

    ok, msg, ds = moi_len_may_bay(ds, "2")
    assert ok and msg == "Mời lên máy bay: VJ1004, VJ1002"
    assert len(ds) == 4

    ok, msg, ds = moi_len_may_bay(ds, "4")
    assert ok and len(ds) == 0


def kiem_tra_4_chay_main_cli():
    """Mục 4: Chạy main.py với chuỗi lựa chọn và kiểm tra thông báo."""
    inputs = "\n".join(
        [
            "1",
            "2", "vj1007", "thường", "25d",
            "2", "VJ1008", "Thường", "31f",
            "2", "VJ1009", "VIP", "3A",
            "3", "0",
            "3", "2",
            "9",
            "4",
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        timeout=10,
    )
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    assert "1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B" in out
    assert "Đã check-in VJ1007" in out
    assert "Lỗi: Ghế 31F đã có người" in out
    assert "Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường" in out
    assert "Lỗi: Số khách phải từ 1 đến 7" in out
    assert "Mời lên máy bay: VJ1004, VJ1002" in out


if __name__ == "__main__":
    kiem_tra_1_xep_va_bat_bien()
    kiem_tra_2_checkin_va_bay()
    kiem_tra_3_moi_khach()
    kiem_tra_4_chay_main_cli()
    print("TAT CA 4 MUC KIEM TRA DEU DAT.")
