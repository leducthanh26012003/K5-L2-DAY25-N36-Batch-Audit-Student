# TEAM · Day 25

- Mã nhóm: 36
- Lớp: L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202604056 | Cao Văn Dương | P1 | Điều phối: nhắc giờ, đổi vòng, soát tên tệp, `TEAM.md`, ghép `present.pdf`, đặt tag `lock-d25` và `submit-d25`. Giữ task lo1, lo2 |
| 2A202603328 | Lê Đức Thanh | P2 | Hướng dẫn: `prelabel_report.md` (T1), `audit_plan.md` (T2, push trước 15:00), mã lỗi, luật quyết định, nguyên nhân gốc, `diagnosis.json`. Giữ task lo3 |
| 2A202604043 | Nguyễn Viết Minh | P3 | Script: `src/batch_checks.py`, `batch_report.json`, `script_note.md`, `fix_lot.py`, `batch_report_sau_sua.json`. Máy chung giữ đủ 6 lô; giữ task lo4 |
| 2A202604055 | Phạm Quang Huy | P4 | QC: `qc.csv` (≥ 60 box, ≥ 8 mỗi lô, ghi seed), `decision.md`. Giữ task lo5 |
| 2A202604057 | Phạm Trần Anh | P5 | Nhật ký: ngân sách 40 lượt soi, `audit_log.csv`, `fix_log.csv`, `model_defect_report.md`, ≥ 3 `tickets/TK-*.md`. Giữ task lo6 |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P2 · Lê Đức Thanh |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P3 · Nguyễn Viết Minh |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P5 · Phạm Trần Anh |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Phạm Quang Huy |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P1 · Cao Văn Dương |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
