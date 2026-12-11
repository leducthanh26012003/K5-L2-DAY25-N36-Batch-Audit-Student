# Danh sách 8 box lo6 chờ QC — P5

Đã chuẩn bị 8 box khác nhau trong bán kính ngang 50 m, từ bản cuối sau sửa Bus. Đây là danh sách cần kiểm tra, CHƯA phải 8 box đã QC đạt.

| STT | Frame | box_id theo JSON cuối | pp_id để tìm trong CVAT | Class | Kết quả |
| --- | --- | --- | --- | --- | --- |
| 1 | s01f43 | p2 | 919 | Car | Chờ kiểm |
| 2 | s01f43 | p11 | 463 | Cyclist | Chờ kiểm |
| 3 | s01f43 | p12 | 12 | Cyclist | Chờ kiểm |
| 4 | s01f56 | p13 | CVAT-4014 | Car | Chờ kiểm |
| 5 | s02f34 | p7 | 317 | Car | Chờ kiểm |
| 6 | s03f57 | p5 | 47 | Car | Chờ kiểm |
| 7 | s04f47 | p6 | 37 | Car | Chờ kiểm |
| 8 | s05f41 | p5 | 698 | Car | Chờ kiểm |

## Cách hoàn tất

1. Mở task 32/job 31 của lo6 đã lưu, tìm đúng frame và pp_id ở bảng.
2. Kiểm tra box với LiDAR và camera theo yêu cầu lỗi: vị trí, kích thước, hướng, đáy và class.
3. Trong `ket-qua/qc_lo6_pending.csv`, box đúng ghi code `OK`, level để trống; box sai ghi mã E1–E8 và level `nang`, `chinh` hoặc `nhe`. Reviewer đã điền P5 theo người dự kiến kiểm, chưa xác nhận đã xem.
4. Giữ nguyên lot_sha256. Nếu sửa hình học thêm, bản mẫu này hết hiệu lực; rút lại trên bản mới.
5. Gửi 8 dòng đã kiểm cho P4 để gộp và xác nhận mẫu chung. Chưa thay qc.csv toàn nhóm bằng file chỉ có lo6.

## Nguồn mẫu và giới hạn

Seed: chuỗi `36`. Danh sách là 8 dòng lo6 đầu tiên trong mẫu do hàm draw chính thức của scripts/qc_sample.py sinh ra tại máy P5 (n=60, per-lot=8). Máy P5 hiện chỉ có lo6_fixed.json, nên các lô khác dùng pre-label gốc. Nếu máy chung có file fixed khác, danh sách rút lại có thể khác; P4 cần thống nhất mẫu cuối cho cả nhóm trước khi kiểm, tổng ít nhất 60 và ít nhất 8 mỗi lô. Bản trích 8 dòng này không thay toàn bộ mẫu ngẫu nhiên chung.

QC lot_sha256: `bfd6715acacb7d23251818c4c5ec705bb884d5ea9c211c7508430a04ccba7c4e`.
SHA-256 toàn file lo6_fixed.json: `f6dd01c0038c671f2705f0c94c7cfd03a5a85bb49e43ede1549171e4fd67623c`.

File CSV để trống code/level có chủ đích; hiện có 0 dòng QC hoàn tất. Không ghi cả 8 dòng OK nếu chưa quan sát.
