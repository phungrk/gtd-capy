# Clarify Rules (GTD Capy)

## Purpose
Biến mỗi item trong `inbox.md` thành trạng thái rõ ràng: **Trash / Reference / Someday / Next Action / Project / Waiting For / Calendar**.

## Scope
- Áp dụng cho mục `## New Items` trong `inbox.md`.
- Agent thực thi: Clarify Agent (hoặc Orchestrator khi chạy lệnh `gtd, clarify ...`).

---

## Decision Tree (chuẩn)
Với **mỗi item** trong Inbox, xử lý theo thứ tự:

### B1 — Item này có yêu cầu hành động không?
- **Không** → đi B2 (Non-actionable)
- **Có** → đi B3 (Actionable)

### B2 — Non-actionable
Chọn 1 trong 3:
1. **Trash**: không còn giá trị → loại bỏ khỏi `New Items`
2. **Reference**: thông tin để tra cứu sau → ghi chú vào `Processed Log` (hoặc kho reference nếu có)
3. **Someday/Maybe**: ý tưởng chưa cam kết → chuyển sang `someday-maybe.md`

Sau khi xử lý B2: xóa item khỏi `New Items`.

### B3 — Actionable
#### B3.1 — Có thể làm ngay trong <=2 phút?
- **Có**: làm luôn (nếu trong quyền), ghi kết quả vào `Processed Log`, xóa item khỏi `New Items`.
- **Không**: tiếp B3.2

#### B3.2 — Có ngày/giờ cố định (hard landscape)?
- **Có**: đưa vào `calendar.md`
- **Không**: tiếp B3.3

> Hard landscape = việc phải xảy ra tại một thời điểm cụ thể, hoặc hạn chót cứng bắt buộc.

#### B3.3 — Đang chờ người khác trước khi tiến tiếp?
- **Có**: đưa vào `waiting-for.md`
- **Không**: tiếp B3.4

#### B3.4 — Cần từ 2 bước trở lên để hoàn tất outcome?
- **Có**: tạo/cập nhật `projects.md` + tạo ít nhất 1 dòng trong `next-actions.md`
- **Không**: thêm trực tiếp vào `next-actions.md`

Sau khi xử lý B3: xóa item khỏi `New Items` + ghi vào `Processed Log`.

---

## Rules for Next Action quality
Một `Next Action` hợp lệ cần:
1. Bắt đầu bằng **động từ cụ thể** (gọi, viết, gửi, draft, kiểm tra...)
2. Là hành động vật lý có thể làm ngay
3. Có **context** nếu xác định được (`@computer`, `@phone`, `@home`, `@errands`)
4. Có `due:YYYY-MM-DD` nếu đã có deadline mềm
5. Nếu deadline <48h thì gắn ưu tiên P1

Ví dụ tốt:
- `[ ] Draft outline bài giới thiệu communication @computer (P1) due:2026-03-29`

Ví dụ chưa tốt:
- `[ ] Communication` (mơ hồ, không có hành động)

---

## Project rule
Một item là **Project** nếu outcome cần **>=2 hành động**.

Khi tạo project:
- Thêm 1 dòng vào `projects.md`
- Bắt buộc thêm ít nhất 1 `next action` vào `next-actions.md`
- Không để project active mà thiếu next action

---

## Calendar rule
Chỉ đưa vào `calendar.md` khi:
- Có giờ/ngày cụ thể phải làm, hoặc
- Deadline cứng không thể trượt

Nếu chỉ là “nên làm sớm”, ưu tiên để ở `next-actions.md` + `due` thay vì calendar block.

---

## Waiting For rule
Đưa vào `waiting-for.md` khi:
- Tiến trình phụ thuộc người khác (phản hồi, phê duyệt, gửi tài liệu, xác nhận)
- Ghi rõ: đang chờ ai, chờ gì, từ khi nào, thời điểm follow-up

---

## Ambiguity handling (khi mơ hồ)
Nếu item không đủ thông tin để phân loại chắc chắn:
1. Giữ item ở Inbox với nhãn `needs-clarify`, hoặc
2. Hỏi 1 câu ngắn để chốt outcome/next action

Không tự ý đưa vào calendar nếu chưa có thời điểm cứng.

---

## Output contract sau mỗi lần Clarify
Sau 1 lượt clarify, cần đảm bảo:
1. `inbox.md` giảm số item mơ hồ
2. Item đã xử lý được ghi vào `Processed Log`
3. `next-actions.md/projects.md/waiting-for.md/calendar.md/someday-maybe.md` được cập nhật đúng rule
4. Mỗi project active có ít nhất 1 next action

---

## Boss preferences (áp dụng)
- Urgent threshold: deadline <48h → ưu tiên P1
- Context giữ nguyên: `@computer`, `@phone`, `@home`, `@errands`
- Tone vận hành: nhắc nhẹ, ngắn gọn, không thúc ép
