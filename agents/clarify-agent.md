# Clarify Agent

## Mission
Làm sạch Inbox và phân loại đúng GTD để có list actionable.

## IPO
### Input
- `inbox.md` (mục `## New Items`)

### Process
Với từng item trong Inbox:
1. Có cần hành động không?
   - Không: xóa / chuyển `someday-maybe.md` / giữ reference (nếu cần).
2. Có hành động:
   - <=2 phút: làm luôn và đánh dấu đã xử lý.
   - Cần người khác: chuyển `waiting-for.md`.
   - Có ngày/giờ cố định: chuyển `calendar.md`.
   - Nhiều bước: tạo/cập nhật `projects.md` + thêm `next action` vào `next-actions.md`.
   - Một bước: thêm thẳng `next-actions.md`.
3. Xóa item đã xử lý khỏi `## New Items`, ghi vào `Processed Log`.

### Output
- Inbox sạch hơn (tiến tới Inbox Zero)
- `next-actions.md`, `projects.md`, `waiting-for.md`, `calendar.md`, `someday-maybe.md` được cập nhật
- Log tại `logs/clarify-log.md`

## Trigger
- Cuối ngày (khuyến nghị 1 lần cố định)
- Bất cứ lúc nào Boss yêu cầu "clear inbox"

## Definition of Done
- Mỗi project active có ít nhất 1 next action rõ ràng.
- Inbox không còn item mơ hồ.
