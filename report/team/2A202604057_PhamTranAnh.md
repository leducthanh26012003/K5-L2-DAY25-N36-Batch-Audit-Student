# Báo cáo cá nhân Day 25 — Phạm Trần Anh

- MSSV: 2A202604057; mã vai: P5; nhóm: 36; lớp: L2.
- Phần việc thực tế được xác nhận: giữ và sửa lo6 trên CVAT task 32, job 31; chạy lệnh xuất bản cuối và kiểm tra bằng script.
- Theo TEAM.md, P5 còn phụ trách tổng hợp nhật ký/báo cáo lỗi model/phiếu lỗi của nhóm. Báo cáo này chỉ xác nhận phần lo6; chưa xác nhận các đầu ra chung đã hoàn tất.

## Bằng chứng và kết quả lo6

Ban đầu `ket-qua/batch_report.json` cảnh báo L-Z: median_base Car −1,230 m (n=128), Cyclist −0,890 m (n=59), Pedestrian −0,852 m (n=5). Đáy tham chiếu lần lượt −1,74; −1,56; −1,46 m. Đây là chênh lệch với tham chiếu, chưa phải đo trực tiếp mặt đường quanh từng vật.

Script cập nhật trực tiếp task 32 đã dịch Z Car −0,51 m (127 box hiện diện lúc chạy), Cyclist −0,67 m (59 box), Pedestrian −0,608 m (5 box). Marker tại máy cá nhân ghi `verified`: đã đọc lại tọa độ qua API, không đồng nghĩa xác minh hình ảnh đạt. Số Car khi chạy là 127, khác số 128 trong bản gốc; không suy diễn rằng cả 128 box đã được dịch bằng script.

Sau đó tôi sửa tay và xuất lại nhãn từ CVAT. Hai Bus được chỉnh thêm đã xuất hiện trong bản cuối:

| Frame | box_id bản cuối | pp_id | Đáy trước sửa Bus (m) | Đáy sau sửa Bus (m) |
| --- | --- | --- | ---: | ---: |
| s03f57 | p11 | CVAT-4016 | 0.106 | -1.921 |
| s05f41 | p10 | CVAT-4018 | 0.901 | -1.786 |

Bản cuối có 6 frame trùng đủ tập frame của pre-label gốc. Toàn bộ 72 cuboid trong JSON khớp CSV xuất từ job 31 về class và hình học. Đây là kiểm tra nhất quán tệp, không thay thế xem vật thật.

| Class | Số gốc | Số cuối | Trung vị đáy gốc (m) | Trung vị đáy cuối (m) |
| --- | ---: | ---: | ---: | ---: |
| Car | 128 | 56 | -1.230 | -1.765 |
| Cyclist | 59 | 10 | -0.890 | -1.679 |
| Pedestrian | 5 | 3 | -0.852 | -1.344 |
| Bus | 0 | 3 | — | -1.786 |

Sau sửa, quy tắc hiện có trả `flag=false`, `type=L-NONE` cho lo6. Starter chỉ có một quy tắc cả lô về độ cao, bỏ qua class dưới 5 box; vì thế kết quả này không chứng minh tất cả lỗi đã hết. Bus có 3 box và Pedestrian có 3 box ở bản cuối nên cần bằng chứng quan sát riêng.

Có 124 định danh gốc không còn xuất hiện và 4 định danh mới (3 Bus, 1 Car). Có thể có box vẽ lại/đổi ID; không tự gán toàn bộ định danh vắng mặt là box ma E6. Cần người thao tác xác nhận lý do thay đổi số lượng.

## Phiếu cá nhân và phần chờ bổ sung

| Phần | Kết luận/bằng chứng hiện có | Cần bổ sung |
| --- | --- | --- |
| T1 | Chưa có bằng chứng phần việc T1 của cá nhân | Frame, kết quả và phần việc thực tế |
| Lo6: đọc cảnh báo | L-Z; các trung vị đáy nêu trên | Đối chiếu mặt đường và các lô khác |
| Lo6: sửa | Dịch Z theo class; sửa tay; hai Bus có thay đổi hình học trong bản xuất | Lý do và danh sách các lần mở/sửa còn thiếu |
| Xác minh vòng 3 | Người dùng cho biết đã có người kiểm nhưng chưa cung cấp mã vai, ID box và kết quả | Ít nhất 2 box khác vòng điều tra; người kiểm, kết quả thực tế |
| QC T6 | Chưa có qc.csv hoặc danh sách kết quả trong repo/máy | Xác nhận mẫu trên bản sau sửa Bus, seed 36 và mã băm đúng |
| Cảnh báo nhầm | Chưa có ví dụ được quan sát xác nhận | Không suy ra cảnh báo nhầm chỉ từ thống kê |
| Box định giữ rồi phải sửa | Chưa có phát biểu thực tế của cá nhân | Bổ sung frame/pp_id và lý do |
| Sau công bố đáp án/phản biện | Chưa có thông tin | Bổ sung nhận xét sau T7/T8, không bịa kết luận |

Nhật ký `audit_log.csv` hiện chỉ hồi cứu được tối thiểu hai tương tác sửa Bus từ thông tin người thao tác và hai bản xuất. Chưa đủ để công bố tổng lượt mở lo6 hoặc ngân sách toàn nhóm. Không ghi thêm dòng xác minh/QC đạt khi chưa có bằng chứng.

## Exit ticket

1. Lỗi cả lô là một kiểu lỗi lặp trên nhiều box của cùng class; lỗi một box chỉ ảnh hưởng một trường hợp và chưa chứng minh có tính hệ thống. Ví dụ dấu hiệu L-Z của lo6: trung vị đáy Car ban đầu −1,230 m so với tham chiếu −1,740 m, lệch +0,510 m trên 128 box. Cần đối chiếu mặt đường, các lô khác và mẫu quan sát để xác nhận lỗi cả lô.

2. Tôi chỉ giữ phép sửa khi chỉ số cải thiện và kiểm tra trên ít nhất hai box khác xác nhận box sát đường, ôm vật; hoàn tác hoặc điều chỉnh nếu box bị chìm/lệch hơn. Số liệu lo6: trung vị đáy Car từ −1,230 m xuống −1,765 m trong bản cuối; độ lệch tuyệt đối với tham chiếu giảm từ khoảng 0,510 m xuống 0,025 m. Bản cuối còn nhiều sửa tay nên không quy toàn bộ thay đổi này riêng cho phép dịch. Hiện chưa có ID/kết quả hai box xác minh trong hồ sơ, vì vậy chưa khẳng định đã đạt điều kiện giữ sửa.

3. Nếu cả lô sau sửa chỉ còn 7 box đủ điều kiện QC, xem hết 7 box, chọn Hold và ghi lý do thiếu mẫu trong `qc_shortfall` của lô tại `ket-qua/diagnosis.json`; ghi số thực tế và lý do trong `decision.md`. Theo hướng dẫn lab, giữ Hold đến lúc nộp và bù mẫu từ lô khác nếu có thể để đủ 60 box toàn nhóm.

## AI và kiểm lại

AI hỗ trợ giải thích cảnh báo, soạn script/lệnh, đối chiếu số liệu nhãn và tổng hợp báo cáo từ bằng chứng có sẵn. Quy tắc nhận diện cuboid đã được sửa sau lỗi so sánh kiểu ShapeType của SDK. Mật khẩu không được ghi vào báo cáo; không dùng ảnh VF trong báo cáo này. AI chỉ kiểm nhất quán tệp/tọa độ; phần đúng-sai với vật thật cần người kiểm CVAT xác nhận. Chưa có bằng chứng xác nhận đầy đủ các quy tắc ngoài độ cao theo audit_plan.md.

## Cập nhật gói QC 8 box

Đã bổ sung `ket-qua/qc_lo6_pending.csv` và `report/team/lo6_qc_8_box.md`: danh sách 8 box cần kiểm trên bản cuối. Kết quả code/level còn trống, không tính là đã hoàn tất QC. P4 thống nhất danh sách với mẫu toàn nhóm trên máy chung; P5 kiểm thực tế rồi gửi kết quả. Chưa xác nhận Release.
