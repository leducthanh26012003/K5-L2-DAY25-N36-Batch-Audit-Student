# Bàn giao lo6 — nhóm 36

Người giữ lô: P5 — Phạm Trần Anh — 2A202604057. Task 32, job 31 trên máy P5.

## Bản cần chuyển cho máy chung

- `ket-qua/lo6_fixed.json`: 6 frame, 72 cuboid; đã khớp toàn bộ hình học với CSV xuất từ CVAT.
- Các dòng lo6 trong `ket-qua/audit_log.csv` và `ket-qua/fix_log.csv`: gộp theo dòng, không ghi đè nhật ký các lô khác.
- `report/team/2A202604057_PhamTranAnh.md`: báo cáo cá nhân có đánh dấu phần còn thiếu.
- `ket-qua/batch_report_sau_sua.json` tại máy P5 chỉ phản ánh các file fixed hiện có ở máy P5. P3 chạy lại trên máy chung với đủ các bản fixed, không ghi đè báo cáo chung bằng báo cáo này.

SHA-256 toàn file: `f6dd01c0038c671f2705f0c94c7cfd03a5a85bb49e43ede1549171e4fd67623c`.

`lot_sha256` chuẩn QC (chỉ tính frames, theo labkit): `bfd6715acacb7d23251818c4c5ec705bb884d5ea9c211c7508430a04ccba7c4e`.

Hai mã băm có cách tính khác nhau; cột lot_sha256 trong qc.csv phải dùng mã chuẩn QC.

## Đối chiếu số liệu

Ban đầu lo6 có L-Z. Bản sau sửa trả L-NONE theo quy tắc hiện có; không thay lịch sử chẩn đoán ban đầu thành không từng có lỗi.

| Class | Số gốc | Số cuối | Trung vị đáy gốc (m) | Trung vị đáy cuối (m) |
| --- | ---: | ---: | ---: | ---: |
| Car | 128 | 56 | -1.230 | -1.765 |
| Cyclist | 59 | 10 | -0.890 | -1.679 |
| Pedestrian | 5 | 3 | -0.852 | -1.344 |
| Bus | 0 | 3 | — | -1.786 |

Hai Bus sửa gần nhất:

| Frame | box_id cuối | pp_id | Đáy trước (m) | Đáy sau (m) |
| --- | --- | --- | ---: | ---: |
| s03f57 | p11 | CVAT-4016 | 0.106 | -1.921 |
| s05f41 | p10 | CVAT-4018 | 0.901 | -1.786 |

Không có frame bị thiếu trong bản xuất. Số box giảm không thể quy cho thiếu frame; cần xác nhận việc xóa/vẽ lại. Định danh gốc vắng mặt: 124; định danh mới: 4; không mặc định coi mọi box vắng là E6.

## Xác minh và QC chưa có bằng chứng đủ

- Chưa nhận được danh sách ít nhất 2 box khác sau sửa, mã vai người xác minh và kết quả.
- Chưa có qc.csv trên GitHub hoặc trong checkout hiện tại; chưa xác định QC đã diễn ra sau sửa Bus.
- P4 rút mẫu trên máy chung sau khi nhận bản cuối và đủ file fixed các lô khác, seed `36`: `python scripts/qc_sample.py draw data --group 36 --fixed ket-qua --out local/qc_final_draw.csv`.
- Nếu rút lại mẫu vì thay bản hình học: lưu mẫu cũ, xem lại mẫu mới rồi mới thay qc.csv. Không sửa hash của đánh giá cũ để giả thành QC bản mới. Lo6 có 72 box trong 50 m, đủ điều kiện lấy ít nhất 8; toàn nhóm cần ít nhất 60.
- Nếu người kiểm đã QC đúng bản cuối, cung cấp danh sách/phiên bản nguồn để đối chiếu hash; không cần tự bịa hoặc đánh dấu OK hàng loạt.
- Nhật ký mở hiện chỉ có hai dòng hồi cứu sửa Bus; đây là mức tối thiểu có bằng chứng, chưa phải tổng ngân sách thực tế. Cần bổ sung mọi lượt mở/kiểm lại không thuộc QC T6.

## Quyết định

Chưa chốt Release chỉ từ L-NONE. Sau khi có xác minh/QC hợp lệ, nhóm chọn Release nếu không còn lỗi cả lô; Hold nếu chưa đủ bằng chứng; Rework nếu còn lỗi cả lô rõ ràng. Nếu Hold/Rework, điền root_cause hợp lệ dựa trên bằng chứng. `final_file` của lo6 là `lo6_fixed.json`. Chưa sửa diagnosis.json/decision.md chung khi thiếu QC và các lô khác.

Bản sửa có tham số theo class khác phép dịch đều một dz; ghi rõ trong diagnosis/fix để không mô tả nhầm một phép dịch chung. Nguyên nhân gốc chưa được chứng minh chỉ bằng số liệu trung vị.

## Cập nhật gói QC 8 box

Đã bổ sung `ket-qua/qc_lo6_pending.csv` và `report/team/lo6_qc_8_box.md`: danh sách 8 box cần kiểm trên bản cuối. Kết quả code/level còn trống, không tính là đã hoàn tất QC. P4 thống nhất danh sách với mẫu toàn nhóm trên máy chung; P5 kiểm thực tế rồi gửi kết quả. Chưa xác nhận Release.
