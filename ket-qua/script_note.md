# Ghi chú script · Nhóm 36

Người viết: P3. Lệnh: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`, sau sửa thêm `--fixed ket-qua --out ket-qua/batch_report_sau_sua.json`.
Chỉ xét box trong bán kính 50 m, tính theo **từng class trong từng lô**. Class dưới 8 box chỉ ghi `it_mau_*`, không cảnh báo.
Mỗi cảnh báo phải thỏa hai điều: vượt ngưỡng tuyệt đối **và** lệch rõ so với trung vị cùng class ở các lô còn lại (ngưỡng lấy từ `audit_plan.md` mục 2).

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Rule | Đo gì | Ngưỡng cảnh báo | Lô bị cảnh báo (bản gốc) · số liệu | Mở box |
|---|---|---|---|---|
| `batch_rule_base` (L-Z) | Trung vị (đáy box − `ctx.ground_z`), tính trên box ≤ 30 m có ≥ 20 điểm nếu class có ≥ 8 box như vậy | \|lệch\| > 0,2 m **và** lệch so với các lô khác > 0,2 m | **lo6**: Car +0,53 m, Cyclist +0,84 m (các lô khác +0,10 / +0,12). **lo1**: Cyclist +0,48 m (40 box gần). **lo4**: Cyclist +0,40 m (20 box gần). lo5 Pedestrian +0,49 m | lo1: 3/3 box hở ~0,4 m (P1), sửa dz −0,38 (script gợi ý −0,365). lo4: 1/3 hở, 1/3 sát đất, 1/3 chìm, nên **không sửa** |
| `batch_rule_size` (L-SIZE) | Trung vị dài/rộng/cao so với cùng class ở lô khác; tỉ lệ box trong Bảng 4.3 | Cả 3 tỉ số cùng chiều, một tỉ số lệch > 10% **và** tỉ lệ trong Bảng 4.3 thấp hơn lô khác > 25 điểm % | **lo4** Car: 3,54 × 1,49 × 1,27 m, bằng 0,877 / 0,856 / 0,852 lần lô khác (4,04 × 1,74 × 1,50 m); 0% box trong Bảng 4.3 so với 57%. Gợi ý ×1,16 | Sửa ×1,16 (giữ đáy). 5 box mở: 1 vừa, 4 còn hơi nhỏ, vì Car ở cả 6 lô đều ngắn hơn Car điển hình 4,42 m (lỗi model) |
| `batch_rule_xy` (L-XY) | Vector trung bình (tâm điểm LiDAR quanh box, nới 0,5 m, bỏ 0,3 m sát đáy − tâm box), trừ đi trung vị các lô khác | Lệch > 0,2 m ở **≥ 2 class** | **lo1**: Car lệch 0,39 m, Cyclist 0,33 m, cùng một hướng. Gợi ý (dx, dy) = (−0,23; +0,28) m | Chưa ai mở box để kiểm; vẫn còn cờ sau khi sửa dz |
| `batch_rule_yaw` (L-YAW) | Tỉ lệ Car/Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | > 30% **và** cao hơn trung vị các lô khác > 20 điểm %, tối thiểu 10 cặp | Bản gốc: không lô nào. Cyclist: lo1 26%, lo3 41%, lo4 20%, lo5 13%, lo6 37% | — |
| `batch_rule_ecode` | Tỉ lệ box có cờ E2/E3/E6 theo class | ≥ 2 lần các lô khác và ≥ 20% box (E2 → L-Z, E3 → L-SIZE; E6 chỉ ghi số) | lo6 Car E2 71% (lô khác 27%); lo4 Car E3 36% (lô khác 1%); lo2 Cyclist E3 27%; lo5 Pedestrian E3 30% | — |

Sau khi sửa (`batch_report_sau_sua.json`): lo1 hết cờ L-Z, lo4 hết cờ L-SIZE (Car 4,11 × 1,72 × 1,48 m, 53% trong Bảng 4.3). lo6 Car hết cờ; lo6 Cyclist đổi chiều thành **−0,25 m** (đáy chìm, chỉ còn 9 box gần sau khi xóa), cần 2 box xác minh trước khi giữ.

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

- **lo4 Cyclist L-Z (+0,40 m trên 20 box gần).** P3 mở 3 box lệch nhất ở 3 frame khác nhau: `pp_id` 647 script đo +0,83 m nhưng mắt thấy đáy sát mặt đất; 817 đáy hở rõ (+0,50 m); 554 script đo +0,61 m nhưng đáy chìm. Chỉ 1/3 box xác nhận, chưa đủ 2/3 nên không sửa. Nguyên nhân khả dĩ: `ground_z` lấy phân vị 5% của vành 0–4 m quanh box, nên Cyclist đứng trên vỉa hè hoặc đường cao bị so với mặt đường thấp hơn bên cạnh.
- **lo3 Cyclist L-YAW chỉ xuất hiện trong báo cáo sau sửa.** lo3 không có file sửa, tỉ lệ ngược đầu vẫn là 41% (17 cặp). Nhưng sau khi lo6 xóa nhiều box, trung vị các lô khác tụt từ 23% xuống 20%, làm hiệu số vượt 20 điểm %. Rule so với các lô khác nên cờ của một lô có thể đổi khi lô khác bị sửa. 17 cặp cũng là mẫu nhỏ.
- **lo5 Pedestrian L-Z (+0,49 m).** Chỉ có 10 box, không đủ box gần nên tính trên mọi box, và chỉ có 2 lô để so (lo1 +0,13, lo2 +0,17). Car (+0,14) và Cyclist (+0,09) của lo5 bình thường. Nhiều khả năng là sai số lẻ trên class ít mẫu.
- **lo2 Cyclist E3 (27%, lô khác 0%).** Cao 1,48 m (lô khác 1,75 m) nhưng rộng 0,78 m (lô khác 0,70 m). Tỉ số 1,03 / 1,13 / 0,84 lẫn chiều, không phải co giãn đều, nên `batch_rule_size` không cờ. lo2 là lô duy nhất không có `pp_id` và `pp_score` ở cả 145 box, nên có thể khác nguồn. 2/2 box lo2 P3 mở ở vòng 3 đều OK.
- **lo5 Pedestrian E3 (30%).** 10 box, dài 0,98 m, vượt mức 0,9 m của Bảng 4.3. Cùng class ít mẫu như trên.
- **Starter `batch_rule_base` (so đáy tuyệt đối với tham chiếu README)** cờ lo1, lo3, lo4. Ở lo3, cờ chỉ do 7 box Pedestrian, nên đây là cờ nhầm.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Bản đầu của `batch_rule_base` đã bỏ sót L-Z Cyclist ở lo1.** Bản đó tính trên mọi box: lo1 +0,21 m so với các lô khác +0,12 m, lệch chỉ 0,09 m, dưới ngưỡng. Box xa hoặc thưa điểm cho mặt đất kém tin cậy và kéo trung vị về 0. P1 mở 3/3 box Cyclist thấy đáy hở ~0,4 m. Nhóm sửa rule: tính trên box ≤ 30 m có ≥ 20 điểm (như cách chọn box ở `audit_plan.md` mục 3, ghi "thay đổi 23:53"); lo1 lên +0,48 m và bị cờ, gợi ý dz −0,365 khớp −0,38 đo bằng mắt. Bài học: không coi lô là sạch chỉ vì script không cờ.
- **Sai class (E4) và box trên chính xe ego (E6).** Script không kiểm class. 3 box ngẫu nhiên lo3 (P3) có 2 box sai class và 1 box vẽ lên xe ego; lo2 có 1 xe van gán Car (P1). Box trong 2,5 m quanh tâm có ở gần như mọi frame: lo1 6, lo2 1, lo3 7, lo4 5, lo5 5, lo6 7 (6 frame mỗi lô). Đây là lỗi model, ghi phiếu lỗi.
- **Ngược hướng đầu/đuôi (L-YAW, E1).** LiDAR không phân biệt được đầu và đuôi. Tỉ lệ ngược đầu tự nhiên của Car đã là 22–38% ở mọi lô (xe đi ngược chiều), nên lỗi xoay 180° trên một phần class sẽ lọt. Cách bù: mở ≥ 2 box gần và xem ảnh camera.
- **Thiếu box (E5) và box ma (E6).** E5 thì script không đo được. E6 chỉ dựa vào số điểm < 5, mà vật ở xa cũng ít điểm. Mở box nghi ngờ và ghi phiếu lỗi, không gán mã `L-*`.
- **Class ít mẫu.** Pedestrian dưới 8 box ở lo3, lo4, lo6. Truck và Bus chỉ có ở lo2 nên không có lô để so. Đối chiếu với Bảng 4.3 và mở trực tiếp box.
- **`ground_z` sai khi box nằm trên bề mặt cao hơn đường** (vỉa hè, dải phân cách), như box 647 của lo4. Bất cứ cờ L-Z nào trên một class cũng phải được ≥ 2/3 box mở xác nhận trước khi sửa.
- **Gợi ý sửa của script chỉ là ước lượng.** dx/dy của L-XY lấy từ tâm điểm thấy được. Sau khi sửa phải chạy lại `--fixed` và mở 2 box khác để xác minh.
