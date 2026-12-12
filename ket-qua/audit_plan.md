# Kế hoạch kiểm định · Nhóm 36

Người lập: P2. Viết trước khi xem box của 6 lô; chỉ dùng số box theo class và danh sách frame (`check_setup.py --data data --counts`).
Mọi chỉ số tính theo **từng class trong từng lô**, chỉ box trong bán kính ngang 50 m. Class có dưới 8 box trong một lô thì chỉ báo "ít mẫu", không kết luận lỗi cả lô cho class đó.

Số box theo class (mỗi lô 6 frame, chưa lọc 50 m):

| Lô | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|
| lo1 | 142 | 69 | 9 | 0 | 0 |
| lo2 | 82 | 34 | 14 | 11 | 4 |
| lo3 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 128 | 59 | 5 | 0 | 0 |

Hệ quả cho kế hoạch: Car và Cyclist đủ box ở cả 6 lô nên là hai class chính để so giữa các lô. Pedestrian dưới 8 box ở lo3, lo4, lo6
nên ở các lô đó chỉ báo "ít mẫu". Truck (11) và Bus (4) chỉ có ở lo2, không có lô khác để so, nên chỉ đối chiếu với Bảng 4.3 và đáy tham chiếu.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- H1 (`L-Z`): có lô mà đáy box của cả một class bị dịch đều theo trục z, vì lỗi cài cảm biến hoặc offset độ cao lặp trên mọi box. Bác bỏ nếu ở mọi lô, trung vị (đáy box − `ground_z`) của mỗi class có |giá trị| ≤ 0,15 m **và** trung vị đáy box lệch đáy tham chiếu README ≤ 0,15 m.
- H2 (`L-SIZE`): có lô mà kích thước của một class bị co hoặc giãn theo cùng một hệ số. Bác bỏ nếu ở mọi lô, trung vị dài/rộng/cao của Car lệch ≤ 8% so với 4,42 × 1,80 × 1,55 m **và** ≥ 80% box mỗi class nằm trong Bảng 4.3.
- H3 (`L-YAW`): có lô mà một class bị quay ngược đầu hàng loạt. Bác bỏ nếu ở mọi lô, tỉ lệ box lệch yaw > 135° so với Car gần nhất trong 8 m (cùng làn) ≤ 15%, tức không cao hơn hẳn các lô khác.
- H4 (`L-XY`): có lô mà tâm box bị dịch cùng một hướng trên mặt bằng. Bác bỏ nếu ở mọi lô, trung vị khoảng cách tâm box → tâm điểm bên trong box ≤ 0,2 m, **hoặc** vector lệch trung bình có độ dài ≤ 0,1 m (lệch ngẫu nhiên, không cùng hướng).
- H5 (`L-NONE`): ít nhất một lô không có lỗi cả lô. Bác bỏ nếu cả 6 lô đều có chỉ số vượt ngưỡng ở mục 2 và mỗi lô đều được xác nhận khi mở box.

Lỗi lẻ (box ma E6, thiếu box E5, vài box sai lẻ) không làm lô hỏng: ghi vào phiếu lỗi, không gán mã `L-*`.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Truck, Bus, Cyclist, Pedestrian | đáy tham chiếu README (Car −1,74 · Truck −1,65 · Bus −1,73 · Cyclist −1,56 · Pedestrian −1,46) và trung vị 5 lô còn lại | lệch > 0,2 m |
| Trung vị (đáy box − `ctx.ground_z`) | như trên | 0 và các lô còn lại | \|lệch\| > 0,2 m |
| Trung vị dài, rộng, cao | như trên | Car 4,42 × 1,80 × 1,55 m; trung vị cùng class ở các lô khác | tỉ số lệch > 10% |
| Tỉ lệ box trong Bảng 4.3 | như trên | các lô còn lại | < 70%, hoặc thấp hơn trung vị các lô khác > 25 điểm % |
| Khoảng cách tâm box → tâm điểm trong box (`ctx.points_in`), và vector lệch trung bình (dx, dy) | Car, Truck, Bus | các lô còn lại | trung vị > 0,3 m **và** vector trung bình dài > 0,2 m |
| Tỉ lệ box lệch yaw > 135° so với Car gần nhất trong 8 m (`ctx.neighbors`) | Car, Cyclist | các lô còn lại | > 30% |
| Tỉ lệ box bị cảnh báo theo mã E1–E8 | mọi class | các lô còn lại | gấp ≥ 2 lần trung vị các lô khác |

Một lô chỉ bị coi là **nghi lỗi cả lô** khi chỉ số vượt ngưỡng **và** lệch rõ so với các lô còn lại. Nếu cả 6 lô cùng lệch như nhau thì đó là lỗi của model, ghi vào báo cáo lỗi model; lô vẫn xét Release.

## 3. Ngân sách 40 lần mở box

T1 đo trên frame Day 24, không thuộc 6 lô, nên không tốn lượt.

| Lô | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 1 | 6 |
| lo2 | 0 | 3 | 2 | 1 | 6 |
| lo3 | 0 | 3 | 2 | 1 | 6 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| Dự phòng chung (cấp cho lô có bằng chứng mơ hồ) | 0 | 0 | 0 | 4 | 4 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box:
- **Vòng 2:** lô bị script cảnh báo thì mở 3 box có độ lệch lớn nhất trên class bị cảnh báo, ưu tiên box gần (≤ 30 m) và có ≥ 20 điểm LiDAR. Lô không bị cảnh báo thì mở 3 box rút ngẫu nhiên, seed là mã nhóm.
- **Vòng 3:** sau khi sửa, mở 2 box **khác** với các box đã mở ở vòng 2, cùng class đã sửa.
- **Dự phòng:** dùng khi 3 box vòng 2 cho kết quả trái nhau, hoặc cần xem camera để xác nhận hướng đầu.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một lô: mở tối đa 3 box, xem view bên (Side/Front) để đo đáy và kích thước, xem ảnh camera khi nghi ngược đầu. Chỉ sửa cả lô khi ≥ 2/3 box mở cho thấy cùng một kiểu lệch, với cùng chiều và độ lớn gần với chỉ số script (sai khác ≤ 0,1 m hoặc ≤ 5%).
- Coi lô không có lỗi cả lô (`L-NONE`) khi không chỉ số nào vượt ngưỡng ở mục 2 **và** 3 box ngẫu nhiên ở vòng 2 không có lỗi chính cùng kiểu. Vẫn mở 3 box để tránh bỏ sót.
- Kết luận lỗi cả lô khi: chỉ số vượt ngưỡng trên một class có ≥ 8 box, lệch rõ so với các lô khác, và ≥ 2/3 box mở xác nhận.
- Sau khi sửa: chạy lại `batch_checks.py --fixed`. Chỉ giữ phép sửa nếu chỉ số về trong ngưỡng **và** 2 box xác minh ở vòng 3 đúng. Chỉ số xấu đi thì hoàn tác.
- Hết lượt của lô mà bằng chứng vẫn mơ hồ: chọn **Hold**, ghi nguyên nhân gốc. Không kết luận lỗi cả lô chỉ dựa trên chỉ số script.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 17:25 (P3): chọn 3 box Car xác nhận lo4 theo nhiều điểm LiDAR nhất (≤ 30 m) thay vì lệch nhất, vì box Car ngắn nhất thường là xe bị che một phần, không đo được kích thước.
- thay đổi 23:53 (P3): `batch_rule_base` đo đáy − mặt đất trên box ≤ 30 m có ≥ 20 điểm (khi class có ≥ 8 box như vậy) thay vì mọi box, vì mặt đất quanh box xa hoặc thưa điểm kém tin cậy: Cyclist lo1 trên mọi box +0,21 m nhưng trên box gần +0,48 m, và P1 mở 3/3 box thấy đáy hở ~0,4 m.
- thay đổi 23:53 (P3): lo4 dùng thêm 3 lượt (tổng 8, vượt mức 6 của lô, lấy từ dự phòng chung) để kiểm cờ L-Z Cyclist mới của script: 1/3 hở, 1/3 sát mặt đất, 1/3 chìm, chưa đủ 2/3 nên không sửa. lo3 dùng 10 lượt cũng lấy từ dự phòng. Tổng toàn nhóm 32/40 tại 23:53.
- thay đổi 12/12 (P2): tổng `opened=Y` cuối cùng là 37/40 theo `scripts/audit_report.py ket-qua/audit_log.csv` (lo1 7, lo2 5, lo3 10, lo4 8, lo5 5, lo6 2; P1 10, P3 18, P4 7, P5 2), còn 3 lượt. Thêm 5 lượt so với 32/40 là 5 box lo5 do P4 mở ở vòng 3. QC 60 box (T6) không tính vào ngân sách.
