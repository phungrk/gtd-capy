# GTD System (Capy x Boss)

Mục tiêu: giữ đầu óc trống, việc nào ra việc đó, làm theo quy trình đơn giản và dùng được ngay.

## Cấu trúc

- `inbox.md` — nơi hứng mọi thứ mới phát sinh (Capture)
- `next-actions.md` — danh sách hành động kế tiếp theo context (Clarify/Organize)
- `projects.md` — dự án có từ 2 bước trở lên
- `waiting-for.md` — việc đang chờ người khác/phản hồi
- `calendar.md` — việc có ngày/giờ cố định
- `someday-maybe.md` — ý tưởng chưa commit
- `weekly-review.md` — checklist review hàng tuần
- `daily/YYYY-MM-DD.md` — nhật ký xử lý trong ngày
- `templates/` — form mẫu để thêm nhanh

---

## Luồng làm việc chuẩn GTD (IPO)

### 1) INPUT
- Đổ hết vào `inbox.md` (không suy nghĩ nhiều, chỉ ghi lại).

### 2) PROCESS
Với từng dòng trong inbox, hỏi nhanh:
1. Có cần hành động không?
2. Nếu không: xóa / lưu reference / đẩy Someday.
3. Nếu có:
   - Nếu làm được trong <=2 phút: làm luôn.
   - Nếu cần người khác: đưa vào `waiting-for.md`.
   - Nếu có ngày cụ thể: đưa vào `calendar.md`.
   - Nếu nhiều bước: tạo/cập nhật trong `projects.md` + thêm bước kế tiếp vào `next-actions.md`.
   - Nếu 1 bước: thêm thẳng `next-actions.md`.

### 3) OUTPUT
- Danh sách sạch để execute:
  - `next-actions.md`
  - `calendar.md`
  - `waiting-for.md`
- Review hàng tuần bằng `weekly-review.md`.

---

## Cách dùng hằng ngày (siêu gọn)

- Sáng: mở `calendar.md` + `next-actions.md`
- Trong ngày: mọi phát sinh quăng vào `inbox.md`
- Chiều/cuối ngày: clear inbox 1 vòng
- Cuối tuần: chạy full `weekly-review.md`

---

## Quy ước ký hiệu

- `[ ]` chưa xong
- `[x]` đã xong
- `@context` bối cảnh làm việc (VD: `@computer`, `@phone`, `@home`)
- `(P1|P2|P3)` mức ưu tiên
- `due:YYYY-MM-DD` deadline mềm

Ví dụ:

- `[ ] Gửi outline proposal cho A @computer (P1) due:2026-03-29`

---

Capy có thể truy cập và cập nhật hệ thống này bất cứ lúc nào theo yêu cầu của Boss.

---

## Agent layer (đã triển khai)

- `agents/inbox-agent.md`
- `agents/clarify-agent.md`
- `agents/weekly-review-agent.md`
- `agents/shop-hunter-agent.md`
- `agents/CONTROL.md` (điểm điều phối)
# gtd-capy
