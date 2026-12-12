# Báo cáo cá nhân · Day 25

- MSSV: 2A202603328
- Họ và tên: Lê Đức Thanh
- Mã vai: P2 · Hướng dẫn (kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc), giữ task CVAT lo3
- Nhóm: 36 · Lớp L2

## Phần việc

**T1 · Đo mốc đối chiếu** ([prelabel_report.md](../../ket-qua/prelabel_report.md))

- Chạy PointPillars của Day 14 với `best_config.json` trên frame s01f28 (L1 Day 24), ra 21 box.
- Tạo task CVAT 1 frame, đẩy pre-label lên, sửa lại rồi xuất kết quả.
- Chi phí sửa pre-label → bản sửa: xóa 10, sửa 5, thêm 1, công 6,5 so với 12 nếu vẽ từ đầu (tiết kiệm 46%).
- `checks.py` của Day 24 chỉ bắt 1/21 box (E2) và bỏ sót box Car thực ra là Truck ngược đầu.

**T2 · Kế hoạch** ([audit_plan.md](../../ket-qua/audit_plan.md))

- Viết 5 giả thuyết H1–H5, mỗi giả thuyết có ngưỡng bác bỏ.
- Chia 40 lượt mở: mỗi lô 3 (vòng 2) + 2 (vòng 3) + 1 dự phòng, cộng 4 dự phòng chung.
- Đặt luật dừng: chỉ sửa cả lô khi ít nhất 2/3 box mở xác nhận. Push lúc 14:58.
- Ngày 12/12, thêm dòng thay đổi ghi tổng cuối 37/40.

**T6 · Chẩn đoán**

- Viết [diagnosis.json](../../ket-qua/diagnosis.json) đủ 6 lô, cập nhật kết luận theo QC: lo5 Rework (model), 5 lô còn lại Release.
- Soạn [decision.md](../../ket-qua/decision.md), [model_defect_report.md](../../ket-qua/model_defect_report.md), TK-503, TK-504 từ số liệu `batch_report*.json`, `flags.csv`, `audit_log.csv`.
- Rút mẫu QC 60 box (seed 36).
- QC 12 box lo3 với mã vai P2.

**lo3 (task trên máy tôi)**

- Tạo task `D25-36-lo3`, đẩy 183 box.
- Tôi hiểu sai cách làm nên đã sửa tay từng box trong CVAT: xóa 112, sửa 27, thêm 10 (150 lượt mở). Khi hiểu ra đề yêu cầu sửa cả lô bằng script, tôi hoàn tác commit (`d9ef0fd`), xóa task và tạo lại task lo3 từ pre-label gốc.
- Đo bằng script cho thấy lo3 không có lỗi cả lô: đáy − mặt đất Car +0,05 m, Cyclist +0,06 m, Car 4,02 × 1,74 × 1,50 m.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công (46%) với Car gần; không tin Cyclist, Pedestrian và box score < 0,6 | 6/6 Car ≤ 25 m, score ≥ 0,9 giữ đúng vị trí; 7/7 Cyclist/Pedestrian bị xóa; 9/9 box score < 0,6 bị xóa hoặc đổi lớp | Đối chiếu với lô Day 25: Car hẹp chiều rộng có lặp không (lo4 thì có, nhỏ đều 0,86 lần) |
| Lô của tôi ở vòng 1 (lo3) | lo3 L-NONE, không sửa cả lô | Đáy − mặt đất Car +0,05 m, Cyclist +0,06 m, Pedestrian +0,00 m; Car 4,02 × 1,74 × 1,50 m (gần lo1, lo5); chỉ 4 box < 5 điểm LiDAR | Vòng 2 chỉ mở vài box để xác nhận |
| Lô của tôi ở vòng 2 (lo1, lo2) | Không mở box; P1 làm vòng 2 cho lo1, lo2 trên máy của P1 | — | — |
| Lô của tôi ở vòng 3 (lo6) | Không mở box; nhật ký lo6 do P5 ghi | Cyclist lo6 sau sửa −0,252 m, tức hạ quá tay | Cần xác minh lại hệ số dz Cyclist của lo6 |
| Một cảnh báo của script mà tôi cho là nhầm | L-Z lo3 ở bản starter của `batch_checks.py` | Starter so Pedestrian với mốc cố định −1,46 m (trung vị −1,73 m, n=7), nhưng đáy − mặt đất thật chỉ +0,00 m | So với mặt đất cục bộ (`ctx.ground_z`) thay vì mốc cố định; bản script của P3 đã làm vậy |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | T1 s01f28 p13 (`pp_id` 12), Car score 0,56 | Thực ra là Truck ngược đầu: sau sửa dài thêm 2,10 m, cao thêm 0,90 m, yaw quay 178° | Script không có luật cho sai lớp hay ngược hướng: thêm luật so kích thước với Bảng 4.3 của lớp khác |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: tôi đổi cách làm lo3, từ sửa tay từng box sang đo bằng script. Lý do: dữ liệu cho thấy 112 box tôi đã xóa có số điểm LiDAR và khoảng score gần giống 71 box tôi giữ, nên không có một luật cả lô nào giải thích được việc xóa. Tôi còn phân vân về lo1, lo3, lo6: ba lô vẫn còn cờ (L-XY, L-YAW, L-Z Cyclist) mà nhóm chưa mở box kiểm, chỉ dựa vào QC không thấy lỗi để chọn Release. *(bổ sung "điều tôi bỏ sót" sau khi Coach công bố đáp án ở T7)*

## Dùng AI

Dùng Claude Code trên máy để chạy PointPillars, tạo task CVAT, chạy `prelabel.py cost`, `batch_checks.py`, `qc_sample.py`, so bản xuất CVAT với pre-label và soạn các tệp trong `ket-qua/`. Chỉ đưa số liệu nhãn (tọa độ, kích thước, số điểm trong box, cờ script), không đưa ảnh camera hay point cloud. Mật khẩu CVAT do tôi tự gõ trong terminal. Việc xem box trong CVAT do người trong nhóm làm. Phần chữ của báo cáo này, kể cả exit ticket, do Claude soạn theo việc và số liệu của tôi; tôi cần đọc lại và sửa bằng lời của mình.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi cả lô lệch cùng chiều trên cả một class, nên một phép sửa chung là đủ. Lỗi một box chỉ xuất hiện lẻ và không cùng chiều. Ví dụ `L-Z` ở lo6: đáy box Car cao hơn mặt đất +0,526 m (73 box gần), Cyclist +0,844 m (38 box), trong khi các lô khác chỉ +0,10 m và +0,116 m. Ai cũng kiểm được bằng `python src/batch_checks.py data` và đọc `batch_rule_base` của lo6. Ngược lại, ở lo3, đáy − mặt đất chỉ +0,05 m, còn lỗi tôi gặp là box ma, sai lớp, mỗi box một kiểu, nên không có `L-*` nào.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số về ngang các lô khác mà không lệch sang phía ngược lại, và box khác với box đã dùng làm bằng chứng cũng đúng. Ở lo1, Cyclist `dz −0,38`: đáy − mặt đất +0,481 → +0,101 m (lô khác +0,116), P1 mở 2 box khác (`pp_id` 523, 400) thấy đáy sát mặt đường, nên giữ. Ở lo6, Cyclist `dz −0,67` đưa đáy từ +0,844 xuống −0,252 m, tức chìm dưới mặt đất. Đây là dấu hiệu sửa quá tay, nên thử lại với dz nhỏ hơn. Với bản sửa tay lo3 của tôi, không có chỉ số cả lô nào cải thiện mà lượt mở vượt ngân sách, nên tôi hoàn tác.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold**, vì dưới 8 box thì mẫu QC không đủ để kết luận. Xem hết 7 box, giữ Hold đến lúc nộp. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) kèm `root_cause`, và ghi số box thực tế cùng seed vào `ket-qua/decision.md`.
