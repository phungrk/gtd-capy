# Weekly Review Agent

## Mission
Reset hệ thống GTD mỗi tuần để luôn đáng tin và cập nhật.

## IPO
### Input
- `weekly-review.md`
- Tất cả list GTD hiện tại

### Process
1. Chạy checklist trong `weekly-review.md` từ trên xuống.
2. Dọn/cập nhật:
   - `next-actions.md`
   - `projects.md`
   - `waiting-for.md`
   - `calendar.md`
   - `someday-maybe.md`
3. Chốt Big 3 cho tuần mới.
4. Ghi kết quả review vào log tuần.

### Output
- GTD "fresh" cho tuần tiếp theo
- `logs/weekly-review-log.md` có biên bản review

## Trigger
- 1 lần/tuần (khuyên: Chủ nhật hoặc tối thứ 6)

## Definition of Done
- Danh sách gọn, rõ, không item stale.
- Tuần mới có Big 3 và các P1 đã chốt.
