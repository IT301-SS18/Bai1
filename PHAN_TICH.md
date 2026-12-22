# PHÂN TÍCH & THIẾT KẾ — VIETJET BOARDING CLI

## 1. Input / Output & Bẫy dữ liệu

### Chức năng 1 — Xem thứ tự lên máy bay
- **Input**: Danh sách hành khách chờ `danh_sach` (không chỉnh sửa danh sách gốc).
- **Trường hợp thường**: In danh sách đã xếp theo thứ tự `STT. <mã> | <nhóm> | ghế <ghế>`.
- **Bẫy 5**: Không sửa danh sách check-in khi chỉ xem; không dùng `sort()` hay `sorted()`.
- **Biên (trống)**: Trả về/in `Không còn khách chờ`.

### Chức năng 2 — Check-in hành khách
- **Input**: `ma_ve`, `nhom`, `ghe` (không phân biệt hoa/thường, có thể có khoảng trắng thừa).
- **Trường hợp thường**: Chuẩn hóa (`VJ1007`, `Thường`, `25D`), thêm vào danh sách, thông báo `Đã check-in <mã>`.
- **Bẫy 2 (Viết khác kiểu)**: `vj1007`, `thường`, `25d` -> hợp lệ, lưu dạng chuẩn.
- **Bẫy 3 (Trùng)**:
  - Mã vé đã tồn tại -> `Lỗi: Hành khách đã check-in: <mã>`
  - Ghế đã có người (kể cả viết thường `31f`) -> `Lỗi: Ghế <ghế> đã có người`
- **Định dạng sai**:
  - Mã vé sai -> `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`
  - Nhóm sai -> `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`
  - Ghế sai -> `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`

### Chức năng 3 — Mời `k` khách đầu danh sách lên máy bay
- **Input**: `k` (chuỗi nhập từ CLI).
- **Trường hợp thường**: Lấy `k` khách đầu sau khi xếp thứ tự, xóa khỏi danh sách chờ, in `Mời lên máy bay: <mã1>, <mã2>, ...`.
- **Bẫy 4**:
  - Danh sách rỗng -> `Không còn khách chờ`
  - `k` không phải số nguyên hoặc `k < 1` hoặc `k > len(danh_sach)` -> `Lỗi: Số khách phải từ 1 đến <n>`
  - Mời hết khách -> danh sách chờ rỗng.

### Chức năng 4 — Thoát
- Dừng vòng lặp CLI an toàn.

---

## 2. Thiết kế khóa so sánh 3 tiêu chí

Mỗi hành khách có khóa `(nhom_rank, am_hang, cot_rank)`:
1. `nhom_rank` (tăng dần): `Hỗ trợ đặc biệt` = `0`, `SkyBoss` = `1`, `Thường` = `2`.
2. `am_hang` (tăng dần của `-so_hang`): hàng lớn (`31`) có `-31` < hàng nhỏ (`12`) có `-12`, nên xếp **giảm dần** theo số hàng.
3. `cot_rank` (tăng dần): `A` = `0`, `B` = `1`, `C` = `2`, `D` = `3`, `E` = `4`, `F` = `5`.

Nhờ vậy Python so sánh tuple trực tiếp mà không đảo chiều từng hàm.

---

## 3. Giải thuật Insertion Sort trên bản chép

1. Sao chép nông danh sách đầu vào: `ket_qua = [khach[:] for khach in danh_sach]`.
2. Với `i` từ `1` đến `len(ket_qua) - 1`:
   - Lưu `hien_tai = ket_qua[i]`, `khoa_hien_tai = khoa_xep_hang(hien_tai)`.
   - `j = i - 1`.
   - Khi `j >= 0` và `khoa_xep_hang(ket_qua[j]) > khoa_hien_tai`:
     - `ket_qua[j + 1] = ket_qua[j]`
     - `j -= 1`
   - `ket_qua[j + 1] = hien_tai`.
3. Trả về `ket_qua`.

### Luồng chương trình (tóm tắt)
`Khởi tạo danh sách` -> `In menu` -> `Đọc lựa chọn` -> (`1`: xếp bản chép & in | `2`: chuẩn hóa, kiểm tra, thêm | `3`: kiểm tra k, mời & xóa | `4`: thoát | `khác`: báo lỗi & lặp lại).

---

## 4. Chạy tay trên 6 khách mẫu

Dữ liệu ban đầu:
1. `VJ1001 | Thường | 12C` -> `(2, -12, 2)`
2. `VJ1002 | SkyBoss | 2A` -> `(1, -2, 0)`
3. `VJ1003 | Thường | 31F` -> `(2, -31, 5)`
4. `VJ1004 | Hỗ trợ đặc biệt | 18B` -> `(0, -18, 1)`
5. `VJ1005 | Thường | 31A` -> `(2, -31, 0)`
6. `VJ1006 | SkyBoss | 1C` -> `(1, -1, 2)`

Thứ tự sau Insertion Sort:
1. `VJ1004 | Hỗ trợ đặc biệt | ghế 18B`
2. `VJ1002 | SkyBoss | ghế 2A`
3. `VJ1006 | SkyBoss | ghế 1C`
4. `VJ1005 | Thường | ghế 31A`
5. `VJ1003 | Thường | ghế 31F`
6. `VJ1001 | Thường | ghế 12C`
