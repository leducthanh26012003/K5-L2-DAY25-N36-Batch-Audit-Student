# Báo cáo cá nhân Day 25 — Phạm Quang Huy

- MSSV: 2A202604055; mã vai: P4; nhóm: 36; lớp: L2.
- Theo `TEAM.md`: giữ lo5 (CVAT task 55, job 54) và phụ trách QC (`qc.csv` ≥ 60 box, `decision.md`).

## Phần việc thực tế

- **Lo5, đã làm:** sửa tay từ đầu trong CVAT, sau đó bỏ bản sửa và giữ pre-label gốc (`L-NONE`). Chi tiết và số liệu ở [lo5_handover.md](lo5_handover.md).
- **Đã kiểm 5 box (3 Car, 2 Cyclist) và ghi vào `audit_log.csv`** (`pass=3`, 5 lượt): hai box còn lại sau sửa tay (Car 680, Cyclist 429) mình xem trong CVAT task 55 và cả hai ôm đúng vật. Ba box đã xóa (Car 868, Car 676, Cyclist 207) là box ma E6: pre-label chiếu lên ảnh camera cam01 chỉ thấy cây và lề đường, không có xe hay người đi xe đạp. Ba box này không mở được trong CVAT vì đã bị xóa ở task 55, nên mình xem qua ảnh camera chiếu từ `calib.json`. Cả 5 box do mình chọn vì nghi ngờ, không ngẫu nhiên.
- **QC lo5 (seed 36, 8 box):** đã chấm và ghi `ket-qua/qc.csv` với `reviewer=P4`: 3 `OK` (Car p29, Car p2 mình xem trong CVAT; Cyclist p27 xem ảnh cận cảnh) và 5 `E6` nặng (3 Cyclist, 2 Pedestrian ôm cây, cột, bụi; xem qua ảnh camera chiếu từ `calib.json`). Mã E6 lặp 5/8 nên luật gợi ý trong `qc_sample.py summary` cho Rework.
- **Chưa làm:** `qc.csv` của 5 lô còn lại (từng người chấm lô của mình, rồi gộp) và `decision.md`. Chưa chốt quyết định lo5: README coi box ma là lỗi lẻ, nên cần QC của các lô khác để biết đây là lỗi riêng của lo5 hay lỗi chung của model.

## Kết quả lo5

Lo5 không có lỗi cả lô. Script không cờ Car và Cyclist; hai cờ còn lại nằm trên Pedestrian (10 box, chỉ có 2 lô để so) và `script_note.md` xếp vào cảnh báo nhầm do ít mẫu.

| Chỉ số | lo5 | Các lô khác |
|---|---:|---:|
| Car: đáy − mặt đất (box ≤ 30 m, ≥ 20 điểm) | +0,145 m | +0,10 m |
| Cyclist: đáy − mặt đất | +0,094 m | +0,404 m |
| Pedestrian `L-Z` (cảnh báo nhầm, 10 box) | +0,494 m | +0,147 m |

Bản cuối của lo5 là pre-label gốc; không nộp `lo5_fixed.json`. Quyết định chưa chốt: lo5 không có lỗi cả lô theo script (`L-NONE`), nhưng QC có 5/8 box E6 nên luật gợi ý cho Rework. Nếu các lô khác của cùng model cũng nhiều box ma thì đó là lỗi model và lo5 vẫn Release.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô lặp cùng chiều và cùng độ lớn trên nhiều box của một class, nên sửa được bằng một phép biến đổi chung. Ví dụ `L-Z` ở lo6: đáy − mặt đất của Car là +0,53 m trên box ≤ 30 m có ≥ 20 điểm, trong khi các lô khác là +0,10 m (`script_note.md`, rule `batch_rule_base`). Cùng chỉ số ở lo5 là +0,145 m nên lo5 không bị cờ. Ngược lại, ở lo1 Pedestrian `pp_id` 430 hở 0,4 m nhưng `pp_id` 683 nằm đúng mặt đất và 9 box lệch không cùng chiều, nên đó là lỗi một box (E2), không phải `L-Z`. Cách kiểm: chạy `python src/batch_checks.py data --out ...` rồi đọc phần `evidence` của lo6 trong `batch_report.json`, và mở 3 box lệch nhất để xem.
2. **Sau một phép sửa, bằng chứng nào cho giữ hay hoàn tác?** Mình đã sửa tay lo5 và đo lại: Cyclist trong Bảng 4.3 từ 94% (49 box) xuống 59% (17 box), đáy trung vị từ −1,58 m lên −1,34 m, lệch 0,22 m so với tham chiếu −1,56 m, vượt ngưỡng 0,2 m của kế hoạch. Chỉ số xấu đi, nhưng khi QC 8 box ngẫu nhiên thì 5/6 box bị xóa trong mẫu là box ma, nên chỉ số này chủ yếu phản ánh việc bỏ box ma chứ chưa chứng minh bản sửa tệ hơn. Mình vẫn bỏ bản sửa tay vì lô không có lỗi cả lô (sửa tay không thêm điểm), không kiểm được lý do từng lần xóa, và giữ pre-label thì công sửa bằng công gốc, không thể vượt 1,2 lần ngưỡng "lô hỏng". Bài học: chỉ số trung vị và số điểm LiDAR không thay được việc xem box, vì cây và bụi cũng có hàng trăm điểm. Cách xác minh trên box khác: mở ít nhất 2 box chưa mở ở vòng điều tra, cùng class đã sửa, đối chiếu đáy với mặt đất và kích thước với Bảng 4.3 trên LiDAR và camera, rồi ghi `pass=3` vào `audit_log.csv`.
3. **Nếu lô chỉ còn 7 box đủ điều kiện QC?** Xem hết 7 box, chọn Hold và giữ Hold đến lúc nộp. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` (Hold bắt buộc có). Ghi số thực tế và seed trong `ket-qua/decision.md`. Lệnh rút mẫu bù box từ lô khác để đủ 60 box toàn nhóm.

## Hỗ trợ AI và giới hạn

AI (Claude) hỗ trợ đọc dữ liệu lo5, tính các chỉ số so sánh 6 lô và soạn báo cáo. Các số trong bảng đầu lấy từ `batch_report.json` và `script_note.md`, tái lập được bằng `src/batch_checks.py`; các số đo thêm (kích thước, yaw, tâm) dùng script phụ chưa nộp. `L-NONE` chỉ nói không có lỗi lặp cùng kiểu theo các luật cả lô; mẫu QC ngẫu nhiên 8 box có 5/8 là E6 (mẫu nhỏ, khoảng sai số rộng), và script không bắt được E1, E4, E5, E6. Phần xem box qua ảnh camera dùng phép chiếu mình viết, chỉ kiểm được trên hai box đã biết là đúng. Nhận định về từng box cần xác nhận trong CVAT. Không có mật khẩu trong báo cáo này.
