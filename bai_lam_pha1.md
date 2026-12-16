# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 06
- **Họ tên:** Hoàng Minh Nghĩa
- **Lớp:** HCM-K25-CNTT6
- **Link repository:** https://github.com/IT301-CNTT6/HCM-K25-CNTT6-CTDL-GT-H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** 3.12.10

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_hoi_vien | O(n)| Vòng lặp duyệt tối đa qua toàn bộ phần tử của danh sách, không tìm thấy hoặc phần tử ở cuối danh sách|
| loc_trung | O(n^2)|Với mỗi phần tử trong n hội viên, phép kiểm tra not in ket_qua trên list có thể duyệt tới k phần tử ở trường hợp xấu nhất |
| goi_het | O(n^2)|Vòng while chạy n lần và mỗi lần gọi ds_cho.pop(0) trên list Python tốn O(m) với m là độ dài hiện tại của list để dịch các phần tử sang trái |

## 4.2. Hàng hội viên chờ dùng máy

> Chấm trực tiếp trên file fitzone/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ x ] enqueue
- [ x ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ x ] size

## 4.3. Lịch tập có nút Hoàn tác

> Chấm trực tiếp trên file fitzone/lich_tap.py.

- [ x ] huy_tap
- [ x ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file fitzone/lich_tap.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_tap, huy_tap xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file fitzone/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
