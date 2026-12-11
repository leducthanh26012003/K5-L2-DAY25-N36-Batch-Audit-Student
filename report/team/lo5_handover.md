# Bàn giao lo5 · Nhóm 36

Người giữ task theo `TEAM.md`: P4. CVAT task `D25-36-lo5` (task 55, job 54).

## Kết luận hiện tại

- Chẩn đoán: `L-NONE` theo các luật cả lô của script (không có lỗi lặp cùng kiểu trên cả class).
- Bản cuối: pre-label gốc `data/lo5/prelabel.json`. **Không có** `lo5_fixed.json` và không có dòng lo5 nào trong `fix_log.csv`.
- QC lo5 (seed 36, 8 box, `ket-qua/qc.csv`): 3 `OK`, 5 `E6` nặng. Mã E6 lặp ở 5/8 box (62,5%), nên luật gợi ý trong `scripts/qc_sample.py summary` cho ra **Rework**.
- Quyết định **chưa chốt**. README coi box ma là lỗi lẻ; nếu các lô khác của cùng model cũng có nhiều box ma trên cây và bụi thì đó là lỗi model và lo5 vẫn Release. Cần QC của các lô khác để so trước khi chốt, và ghi lý do trong `decision.md`.

## Bằng chứng `L-NONE`

**Từ báo cáo script của nhóm** (`ket-qua/batch_report.json`, tái lập bằng `python src/batch_checks.py data --out ...`). Chỉ đo box trong 50 m.

| Chỉ số | lo5 | Các lô khác |
|---|---:|---:|
| Car: đáy − mặt đất (box ≤ 30 m, ≥ 20 điểm, n = 55) | +0,145 m | +0,10 m |
| Cyclist: đáy − mặt đất (n = 28) | +0,094 m | +0,404 m (trung vị 5 lô còn lại; lo1, lo4, lo6 đều cao) |
| Cờ còn lại | Pedestrian `L-Z` (+0,494 m) và `E3` (30%) | — |

Hai cờ Pedestrian đều trên class chỉ có 10 box và chỉ có 2 lô để so, nên `ket-qua/script_note.md` (mục 2) xếp vào cảnh báo nhầm do ít mẫu. Car và Cyclist của lo5 không bị cờ.

**Đo thêm trên pre-label gốc của cả 6 lô** bằng script phụ của P4, chưa nộp vào repo, nên chỉ để tham khảo.

| Chỉ số (Car) | lo5 | Các lô khác | Lô lệch rõ |
|---|---:|---:|---|
| Trung vị dài × rộng × cao (m) | 4,12 × 1,74 × 1,50 | 3,99–4,39 × 1,72–1,83 × 1,49–1,56 | lo4: 3,54 × 1,49 × 1,27 |
| Box lệch yaw > 135° so với Car gần nhất ≤ 8 m | 20/65 (31%) | 22–38% | không lô nào |
| Khoảng cách tâm box → tâm điểm trung vị | 0,95 m | 0,81–1,19 m | không lô nào |

Cyclist lo5: 49 box, 94% trong Bảng 4.3, đáy − mặt đất +0,03 m, ngược yaw 3/23, không lệch so với lô khác.

## Thử sửa tay đã bỏ

P4 đã sửa tay trong CVAT task 55 từ đầu. Bản export có 82 box từ 182 box gốc (60 giữ, 10 sửa, 112 xóa, 11 thêm, công sửa 49,6). Nhóm bỏ bản này vì:

1. Hướng của đề là sửa cả lô bằng script khi có lỗi cả lô. Lo5 không có, nên không cần sửa. Lo3 cũng đã được hoàn tác theo hướng này.
2. Không kiểm được lý do từng lần xóa (export không lưu lý do). Mẫu QC cho thấy phần lớn box bị xóa mà đã xem là box ma (5 trong 6 box mẫu đã bị xóa), nên nhiều lần xóa nhiều khả năng đúng. Lúc đầu nhóm ngờ nhiều box bị xóa là vật thật vì có nhiều điểm LiDAR; ảnh cho thấy cây và bụi cũng có hàng trăm điểm, nên số điểm không phân biệt được. Việc bỏ bản sửa tay vì thế không dựa vào chuyện xóa nhầm. Giữ pre-label thì công sửa bằng công gốc, không thể vượt 1,2 lần công gốc (ngưỡng "lô hỏng" của rubric), và lô không có lỗi cả lô thì sửa tay không thêm điểm.
3. Chỉ số Cyclist đổi sau sửa: 49 → 17 box, trong Bảng 4.3 từ 94% xuống 59%, đáy −1,58 → −1,34 m (tham chiếu −1,56 m). Phần lớn do bỏ các box Cyclist ma, nên chỉ số này không đủ để kết luận bản sửa tệ hơn.

Bản sửa tay chỉ giữ ở máy P4 (`local/backup_truoc_pull/lo5_fixed.json`), không nộp. CVAT task 55 vẫn chứa bản sửa tay. Muốn xem pre-label gốc, tạo task mới từ `data/lo5/cvat.zip` rồi đẩy `data/lo5/prelabel.json` vào.

## Nhật ký

`audit_log.csv` có **5 dòng lo5** (P4, `pass=3`, `scope=box`, `fixed=N` vì lo5 giữ pre-label). Ba dòng nháp cũ đã bỏ vì chưa xác nhận đã mở trong CVAT. Tổng nhóm 37/40 lượt, còn 3. Box ghi theo vị trí `p<n>` trong pre-label gốc.

| Frame | box_id | pp_id | Class | Kết quả | Cách xem |
|---|---|---:|---|---|---|
| s05f19 | p17 | 680 | Car | `OK`: ôm đúng xe | CVAT task 55 (bản sửa tay) |
| s01f40 | p1 | 429 | Cyclist | `OK`: ôm đúng người đi xe đạp | CVAT task 55 (bản sửa tay) |
| s05f19 | p33 | 868 | Car | `E6` nặng: box ma, chỉ có cây và lề đường | ảnh camera chiếu từ `calib.json` |
| s01f40 | p9 | 676 | Car | `E6` nặng: box ma, chỉ có cây và lề đường | ảnh camera chiếu từ `calib.json` |
| s05f19 | p23 | 207 | Cyclist | `E6` nặng: box ma, không có người đi xe đạp | ảnh camera chiếu từ `calib.json` |

Ba box ma đã bị xóa ở task 55 nên không mở được trong CVAT, P4 xem qua ảnh camera (cam01) với box pre-label gốc chiếu bằng `calib.json`, rồi xác nhận. Cách chiếu đã được kiểm trên hai box 680 và 429: chiếu thẳng tọa độ box vào ma trận camera, không đổi trục sang KITTI (đổi trục cho kết quả sai). Ảnh lưu ở `local/audit_visual/`, không nộp.

Cả 5 box được chọn vì nghi ngờ (nhiều điểm LiDAR, từng bị xóa hoặc sửa), không ngẫu nhiên, nên 3/5 box ma không đại diện cho cả lô. Theo README, E6 là lỗi lẻ, ghi vào phiếu lỗi model, không gán `L-*`.

## QC lo5

Mẫu rút bằng `python scripts/qc_sample.py draw data --group 36 --fixed ket-qua --out local/qc_final_draw.csv`, `lot_sha256` của lo5 là `2f078c946466f279fbb2a495ed8d2ae1e55df723ea544c1c4b3b7c1e44123b96`. Lo5 có đúng 8 box, đều là box rút theo lô. P4 là reviewer; `ket-qua/qc.csv` hiện chỉ có 8 dòng lo5.

| Frame | box_id | pp_id | Class | Kết quả | Cách xem |
|---|---|---:|---|---|---|
| s01f40 | p20 | 37 | Cyclist | `E6` nặng | ảnh camera, ở xa 32 m nên chắc chắn mức trung bình |
| s01f40 | p27 | 450 | Cyclist | `OK` | ảnh cận cảnh cam09 |
| s01f40 | p28 | 39 | Cyclist | `E6` nặng, ôm cây non có hoa | ảnh camera |
| s02f33 | p22 | 717 | Cyclist | `E6` nặng, cột tối và cây | ảnh camera |
| s02f33 | p29 | 617 | Car | `OK` | CVAT task 55 |
| s05f19 | p2 | 570 | Car | `OK` | CVAT task 55 |
| s05f19 | p7 | 885 | Pedestrian | `E6` nặng, bụi cây | ảnh camera |
| s05f19 | p31 | 754 | Pedestrian | `E6` nặng, bụi cây | ảnh camera |

Sáu box đã bị xóa ở task 55 nên xem qua ảnh camera chiếu từ `calib.json`, không mở trong CVAT. Mẫu chỉ đúng nếu file cuối của lo1–lo4 không đổi (thứ tự rút theo từng lô); trước khi nộp chạy lại lệnh rút mẫu và so lại 8 dòng này.

## Việc còn lại

1. Phiếu lỗi model: đã soạn `ket-qua/tickets/TK-501.md` (box ma ôm cây và bụi) và `TK-502.md` (box trên xe thu dữ liệu). Nhóm cần ít nhất 3 phiếu, phiếu thứ 3 do P5.
2. Kế hoạch (`audit_plan.md` mục 4) yêu cầu 3 box ngẫu nhiên, seed 36, cho lô `L-NONE`. Mẫu QC seed 36 đã là 8 box ngẫu nhiên của lo5, có thể dùng thay; nếu coi như vậy thì ghi vào mục "Thay đổi sau khóa". Nhóm còn 3 lượt mở.
3. QC các lô khác: từng người chấm lô của mình, rồi gộp vào `ket-qua/qc.csv`. Cần ít nhất 60 box, ít nhất 8 mỗi lô, và ghi seed 36 trong `decision.md`.
4. Chốt quyết định lo5 (Release hay Rework) sau khi so với QC của các lô khác.
5. Không đưa `lo5_fixed.json` vào `ket-qua/` và không nộp gói `BanGiao_Lo5_*.zip` cũ.

## Giới hạn kết luận

- `L-NONE` nghĩa là các luật cả lô hiện có (`L-Z`, `L-SIZE`, `L-YAW`, `L-XY`, mã E) không cờ class đủ mẫu của lo5. Mẫu QC ngẫu nhiên 8 box lại cho thấy 5/8 là box ma (E6), một lỗi lẻ mà script không bắt được; mẫu nhỏ nên khoảng sai số rộng.
- Script không bắt được ngược đầu (E1), sai class (E4), thiếu box (E5) và box ma (E6). Các lỗi lẻ này ghi vào phiếu lỗi, không gán mã `L-*`.
- Không có cờ không chứng minh được lo5 hoàn toàn sạch, chỉ cho thấy không có lỗi lặp cùng kiểu trên cả class.
