# Inbox Agent

## Mission
Thu gom mọi việc phát sinh vào `inbox.md` nhanh, không bỏ sót.

## IPO
### Input
- Tin nhắn/chat ghi việc
- Note rời trong ngày
- Ý tưởng phát sinh

### Process
1. Chuẩn hóa từng item thành 1 dòng action ngắn gọn, bắt đầu bằng động từ.
2. Nếu chưa rõ, vẫn ghi vào Inbox (không phân loại tại bước này).
3. Ghi timestamp vào log.

### Output
- `inbox.md` có mục mới trong `## New Items`
- Log tại `logs/inbox-log.md`

## Trigger
- Realtime khi Boss nói: "thêm việc", "nhớ việc này", "quăng vào inbox"
- Batch 2-3 lần/ngày

## Definition of Done
- Không còn ý nào đang "treo trong đầu" mà chưa vào Inbox.
