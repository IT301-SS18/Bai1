"""Giao diện dòng lệnh (CLI) cho Vietjet Boarding CLI."""

from len_may_bay import check_in, make_passengers, moi_len_may_bay, xem_thu_tu


def in_menu():
    """In menu chính của chương trình."""
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp điều khiển chính của CLI."""
    danh_sach_cho = make_passengers()

    while True:
        in_menu()
        lua_chon = input("Chọn chức năng (1-4): ").strip()

        if lua_chon == "1":
            thu_tu = xem_thu_tu(danh_sach_cho)
            if not thu_tu:
                print("Không còn khách chờ")
            else:
                for idx, (ma_ve, nhom, ghe) in enumerate(thu_tu, start=1):
                    print(f"{idx}. {ma_ve} | {nhom} | ghế {ghe}")

        elif lua_chon == "2":
            ma_ve = input("Mã vé: ")
            nhom = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            ghe = input("Ghế: ")
            ok, thong_bao = check_in(danh_sach_cho, ma_ve, nhom, ghe)
            if ok:
                print(thong_bao)
            else:
                print(f"Lỗi: {thong_bao}")

        elif lua_chon == "3":
            if not danh_sach_cho:
                print("Không còn khách chờ")
                continue
            so_khach = input("Số khách cần mời: ")
            ok, thong_bao, danh_sach_moi = moi_len_may_bay(danh_sach_cho, so_khach)
            if ok:
                danh_sach_cho = danh_sach_moi
                print(thong_bao)
            else:
                print(f"Lỗi: {thong_bao}")

        elif lua_chon == "4":
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 4")


if __name__ == "__main__":
    main()
