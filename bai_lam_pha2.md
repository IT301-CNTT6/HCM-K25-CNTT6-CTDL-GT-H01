# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 06
- **Họ tên:** Hoàng Minh Nghĩa
- **Lớp:** HCM-K25-CNTT6-CTDL-GT-H01
- **Link repository:** https://github.com/IT301-CNTT6/HCM-K25-CNTT6-CTDL-GT-H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Claude
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://claude.ai/chat/e21829b3-492e-3aac-a35e-7959763ba72f

## 4.6. Hội viên rời hàng chờ

> Chấm trực tiếp trên file fitzone/hang_doi.py (phương thức roi_hang).

- [ x ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file fitzone/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("GY-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có GY-111, hội viên đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng GY-111, GY-222, GY-333; hội viên cuối rời hàng, sau đó thêm GY-444
   roi_hang trả True; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm GY-444: to_list() = ['GY-111', 'GY-222', 'GY-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng GY-111, GY-222; gọi roi_hang("GY-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng: trả False, hàng vẫn rỗng (head, tail đều None, size() = 0)| Không có|
| TH2. Hàng chỉ có 1 hội viên, hội viên đó rời hàng |Đúng: trả True, head và tail đều về None, size() = 0 | Không có|
| TH3. Hội viên cuối rời hàng, sau đó thêm 1 hội viên mới | Đúng: sau khi rời hàng còn [GY-111, GY-222], tail trỏ GY-222; sau khi thêm còn [GY-111, GY-222, GY-444], size() = 3| Không có|
| TH4. Mã hội viên không có trong hàng | Đúng: trả False, hàng giữ nguyên [GY-111, GY-222], size() = 2| Không có|

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) | Xấu nhất value ở cuối hàng hoặc không có, phải duyệt cả n node|
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(n)|Chỉ cần gán lại truoc.next = hien_tai.next (và cập nhật head/tail/size nếu cần), không phải duyệt |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, vẫn là O(n). Danh sách liên kết đôi chỉ giúp gỡ node không cần biết node đứng trước, mà bước gỡ vốn đã O(1). Bước tìm node có giá trị value vẫn phải duyệt từ đầu hàng nên vẫn O(n)
