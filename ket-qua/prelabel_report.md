# Pre-label có tiết kiệm công không · Nhóm 36

Frame Day 24 đã đo: s01f28 (phần L1 Day 24) · pre-label: PointPillars Day 14 với `best_config.json` (score ≥ 0,3, 50 m), 21 box ·
bản CSV sau khi sửa: `local/t1_final.csv` (task CVAT 9, job 8, P2 sửa) · bản Day 24 so sánh: `local/day24_v1.csv`
= `r1_L1_T_lan3.csv` (bản tác giả L1 đã sửa ở Day 24; nhóm chưa có bản v1 do Coach chỉ định) ·
lệnh: `python scripts/prelabel.py cost <a> <b> --frame s01f28`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 6 | 5 | 10 | 1 | 6,5 |
| pre-label → Day 24 v1 | 10 | 0 | 11 | 2 | 5,3 |
| bản bạn sửa → Day 24 v1 | 5 | 6 | 1 | 1 | 4,3 |

Vẽ mới toàn bộ tốn 1 × số box = 12. Sửa pre-label tốn 6,5, tức tiết kiệm được 1 − 6,5/12 ≈ **46 %** (so với Day 24 v1: 1 − 5,3/12 ≈ 56 %).
Phần lớn công đến từ **xóa 10 box** (3,0) — 7/7 box Cyclist/Pedestrian và 3 Car score thấp — và **5 box Car phải nới rộng** (2,5).
Bản tôi sửa vẫn cách Day 24 v1 công 4,3: hai lượt sửa người khác nhau lệch nhau chủ yếu ở kích thước (6 box "sửa"), nên chính nhãn người cũng còn sai số.

Một lỗi `checks.py` bắt được: `p18` (pp_id 17, Pedestrian, 25,4 m, 40 điểm) cờ **E2** (luật `R_DAY`, đáy lệch mặt đất); box này đã bị xóa khi sửa.
`checks_starter.py` Day 24 chỉ cờ 1/21 box.
Một lỗi nó bỏ sót: `p13` (pp_id 12, Car, 12,2 m, score 0,56) thực ra là **Truck ngược đầu** (E4 + E1): sau sửa dài thêm 2,10 m, cao thêm 0,90 m, yaw quay 178°.
Script không có luật cho sai lớp hay ngược hướng. Nó cũng bỏ sót 7 box Car hẹp chiều rộng 0,12–0,44 m (5 box vượt ngưỡng sửa 0,2 m) vì chiều rộng gốc vẫn gần khoảng Bảng 4.3.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f28 | p2 (pp_id 1) | Car | 0,97 | 12,7 m, 857 điểm LiDAR; giữ nguyên, không đổi số nào, và khớp Day 24 v1 |
| s01f28 | p9 (pp_id 8) | Car | 0,83 | 38,9 m, 71 điểm; giữ nguyên khi sửa, khớp vị trí Day 24 v1 |
| s01f28 | p10 (pp_id 9) | Car | 0,83 | 44,1 m, 47 điểm; giữ nguyên khi sửa, yaw chỉ lệch 7° so với p9 phía trước cùng làn |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f28 | p13 (pp_id 12) | Car | 0,56 | thật là Truck, ngược đầu: phải đổi lớp, xoay 178°, dài thêm 2,10 m |
| s01f28 | p20 (pp_id 19) | Car | 0,35 | tâm cách cảm biến 1,3 m, gần như trùng vị trí xe thu dữ liệu: đã xóa khi sửa |
| s01f28 | p18 (pp_id 17) | Pedestrian | 0,44 | 40 điểm, đáy lệch mặt đất (checks cờ E2): đã xóa khi sửa |

Tôi tin model ở **Car gần (≤ 25 m) có score ≥ 0,9**, vì 6/6 box loại này giữ đúng vị trí và hướng (|dx|, |dy| ≤ 0,14 m, yaw lệch 0°),
nhưng 5/6 box phải nới chiều rộng 0,17–0,44 m. Tôi không tin model ở **Cyclist và Pedestrian** (7/7 box bị xóa) và **box score < 0,6** (9/9 box bị xóa hoặc đổi lớp).
Điểm yếu cần đối chiếu ở T5: Car bị **hẹp chiều rộng có hệ thống** (5/11 box Car giữ lại phải nới rộng quá 0,2 m, trung bình +0,35 m).
