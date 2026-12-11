# Ghi chú script · Nhóm 36

Người viết: P3. Lệnh: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`.
Chỉ xét box trong bán kính 50 m, tính theo **từng class trong từng lô**. Class dưới 8 box chỉ ghi `it_mau_*`, không cảnh báo.
Mỗi cảnh báo phải thỏa hai điều: vượt ngưỡng tuyệt đối **và** lệch rõ so với trung vị cùng class ở các lô còn lại (ngưỡng lấy từ `audit_plan.md` mục 2).

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Rule | Đo gì | Ngưỡng cảnh báo | Lô bị cảnh báo · số liệu |
|---|---|---|---|
| `batch_rule_base` (L-Z) | Trung vị (đáy box − `ctx.ground_z`) | \|lệch\| > 0,2 m **và** lệch so với các lô khác > 0,2 m | **lo6**: Car +0,52 m (lô khác +0,08), Cyclist +0,55 m (lô khác +0,12), Pedestrian +0,87 m (5 box, ít mẫu). Gợi ý `dz` −0,44 m. lo5 Pedestrian +0,49 m (xem mục 2) |
| `batch_rule_size` (L-SIZE) | Trung vị dài/rộng/cao so với cùng class ở lô khác; tỉ lệ box trong Bảng 4.3 | Cả 3 tỉ số cùng chiều, một tỉ số lệch > 10% **và** tỉ lệ trong Bảng 4.3 thấp hơn lô khác > 25 điểm % | **lo4** Car: 3,54 × 1,49 × 1,27 m, bằng 0,877 / 0,856 / 0,852 lần lô khác (4,04 × 1,74 × 1,50 m); 0% box trong Bảng 4.3 so với 57%. Gợi ý hệ số ×1,16 |
| `batch_rule_xy` (L-XY) | Vector trung bình (tâm điểm LiDAR quanh box, nới 0,5 m, bỏ 0,3 m sát đáy − tâm box), trừ đi trung vị các lô khác | Lệch > 0,2 m ở **≥ 2 class** | **lo1**: Car lệch 0,39 m, Cyclist lệch 0,33 m, cùng một hướng. Gợi ý dịch box (dx, dy) = (−0,23; +0,28) m |
| `batch_rule_yaw` (L-YAW) | Tỉ lệ Car/Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | > 30% **và** cao hơn trung vị các lô khác > 20 điểm %, tối thiểu 10 cặp | Không lô nào. Cyclist: lo1 26%, lo3 41%, lo4 20%, lo5 13%, lo6 37% (lo2 chỉ 3 cặp) |
| `batch_rule_ecode` | Tỉ lệ box có cờ E2/E3/E6 theo class | ≥ 2 lần các lô khác và ≥ 20% box (E2 → L-Z, E3 → L-SIZE; E6 chỉ ghi số) | lo6 Car E2 71% (lô khác 27%); lo4 Car E3 36% (lô khác 1%); lo2 Cyclist E3 27%; lo5 Pedestrian E3 30% |

Sau khi sửa (`batch_report_sau_sua.json`): lo4 hết cờ L-SIZE (Car 4,11 × 1,72 × 1,48 m, 53% trong Bảng 4.3).

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

- **Starter `batch_rule_base` cờ L-Z ở lo1, lo3, lo4.** Starter so đáy tuyệt đối với đáy tham chiếu README. Cyclist lo1 −1,18 m và lo4 −1,14 m (tham chiếu −1,56 m) trông như "bay cao". Nhưng so với mặt đất quanh box thì chỉ +0,21 m, vì mặt đường ở các frame này cao hơn. Ở lo3, cờ chỉ do Pedestrian (7 box). Nhóm đổi rule sang so với `ground_z` và với các lô khác, nên ba cờ này không còn.
- **lo5 Pedestrian L-Z (+0,49 m).** Chỉ có 10 box, và chỉ 2 lô đủ 8 box Pedestrian để so (lo1 +0,13, lo2 +0,17). Car (+0,14) và Cyclist (+0,03) của lo5 bình thường. Một lỗi độ cao do cảm biến sẽ làm lệch mọi class như lo6, nên đây nhiều khả năng là sai số lẻ trên class ít mẫu. Cần mở box trước khi kết luận.
- **lo2 Cyclist E3 (27%, lô khác 0%).** Cao 1,48 m (lô khác 1,75 m) nhưng rộng 0,78 m (lô khác 0,70 m). Tỉ số 1,03 / 1,13 / 0,84 lẫn chiều, không phải co giãn đều, nên `batch_rule_size` không cờ, chỉ `batch_rule_ecode` cờ. lo2 cũng là lô duy nhất để trống `pp_score` ở cả 145 box và có Car gần kích thước chuẩn hơn (4,39 × 1,83 × 1,56 m), nên có thể khác nguồn. Coi là nghi, chưa kết luận.
- **lo5 Pedestrian E3 (30%).** Có 10 box, dài 0,98 m, vượt mức 0,9 m của Bảng 4.3. Cũng là class ít mẫu, cùng nguồn với cờ L-Z ở trên.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Ngược hướng đầu/đuôi (L-YAW, E1).** LiDAR không phân biệt được đầu và đuôi xe. Tỉ lệ ngược đầu tự nhiên của Car so với Car gần nhất đã là 22–38% ở mọi lô (xe đi ngược chiều), nên rule chỉ bắt được khi một lô vọt hẳn lên. Lỗi xoay 180° trên một phần class sẽ lọt. Cách bù: với lô nghi ngờ, mở ≥ 2 box Cyclist hoặc Car gần và xem ảnh camera.
- **Box ma (E6) và thiếu box (E5).** E6 chỉ dựa vào số điểm < 5, mà vật ở xa hoặc bị che cũng ít điểm. E5 thì script không đo được. Đây là lỗi lẻ: mở box nghi ngờ và ghi vào phiếu lỗi, không gán mã `L-*`.
- **Class ít mẫu.** Pedestrian dưới 8 box ở lo3, lo4, lo6. Truck (8) và Bus (2) chỉ có ở lo2 nên không có lô để so. Cách bù: đối chiếu với Bảng 4.3 và đáy tham chiếu, mở trực tiếp box.
- **Lệch nhỏ dưới ngưỡng.** Lệch tâm < 0,2 m, kích thước < 10% hay đáy < 0,2 m sẽ không bị cờ. Riêng Car thì vector tâm điểm − tâm box luôn lệch sẵn khoảng 0,1–0,2 m ở mọi lô, do chỉ thấy một mặt xe. Cách bù: xem view bên (Side/Front) khi mở box và đo trực tiếp.
- **Gợi ý sửa của script chỉ là ước lượng.** dx/dy của L-XY lấy từ tâm điểm thấy được, nên có thể thiếu so với độ lệch thật. Sau khi sửa phải chạy lại `--fixed` và mở 2 box khác để xác minh.
