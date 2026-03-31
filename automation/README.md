# GTD Reminder v1

Mục tiêu: tạo check-in tự động theo cadence `07:00 / 12:00 / 16:00` với rule urgent `<48h` và tôn trọng deep work.

## Files

- `reminder_policy.json` — cấu hình lịch nhắc + anti-spam.
- `reminder_worker.py` — đọc `next-actions.md` + `calendar.md`, build tin nhắc.
- `reminder_state.json` — state dedupe (`lastSentAt`), tự sinh khi chạy.

## Test nhanh

```bash
python3 automation/reminder_worker.py --force --print-only
```

## Chạy tự động bằng cron (local)

Mở crontab:

```bash
crontab -e
```

Thêm 3 dòng:

```cron
0 7,12,16 * * * cd /Users/phungnguyen/workspace/lab/gtd-capy && /usr/bin/python3 automation/reminder_worker.py > logs/reminder-$(date +\%F-\%H\%M).log 2>&1
```

> Dòng trên sẽ generate message + lưu state + log. Nếu muốn gửi ra chat tự động, nối thêm bước "send" theo kênh đang dùng.

## Rule v1

- Quiet hours: 23:00–07:00.
- Dedupe: không nhắc liên tiếp trong <3 giờ.
- Top 3 ưu tiên theo `(P1/P2/P3)` + deadline `due:YYYY-MM-DD`.
- Urgent: task có deadline trong `<48h`.
- Deep work nudge: nhắc nhẹ gần block 09:00–10:00.
