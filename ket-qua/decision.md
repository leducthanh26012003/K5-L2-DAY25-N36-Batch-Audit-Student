# Quyết định cho 6 batch · Nhóm 36

Seed QC: `random.seed("36")` · lệnh: `python scripts/qc_sample.py draw data --group 36 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 12, lo2 9, lo3 12, lo4 11, lo5 8, lo6 8)

Tổng hợp bằng `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`. Kết quả: 55/60 box OK. Cả 5 lỗi đều là E6 nặng, đều ở lo5.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-Z Cyclist (đã sửa) | 0/12 | 0/12 | — | Cyclist đáy − mặt đất +0,481 → +0,101 m sau `dz −0,38`; 3/3 box mở xác nhận, vòng 3 2/2 OK. Cờ L-XY còn trong `batch_report_sau_sua.json` (lệch 0,37 m) nhưng QC 12/12 OK, 0 E7 |
| lo2 | Release | không | 0/9 | 0/9 | — | Car đáy −1,753 m (tham chiếu −1,74); 5 box mở: 4 OK, 1 E4 lẻ; QC 9/9 OK |
| lo3 | Release | không | 0/12 | 0/12 | — | `batch_report.json` L-NONE; cờ L-YAW Cyclist sau sửa chỉ 17 cặp; QC 12/12 OK, 0 E1 |
| lo4 | Release | L-SIZE Car (đã sửa) | 0/11 | 0/11 | — | Car 3,54 × 1,49 × 1,27 → 4,11 × 1,72 × 1,48 m, 0% → 53% trong Bảng 4.3; QC 11/11 OK, 0 E3 |
| lo5 | **Rework** | E6 lặp (box ma) | 0/8 | 5/8 | model | QC 5/8 box E6 nặng (62,5% > 30%) trên Cyclist và Pedestrian, trong khi 5 lô còn lại 0/52 E6; thêm 3/5 box mở ở vòng 3 cũng là E6 (TK-501, TK-502) |
| lo6 | Release | L-Z mọi class (đã sửa) | 0/8 | 0/8 | — | Car +0,526 → +0,052 m; Cyclist còn cờ −0,252 m nhưng chỉ n=9, QC 8/8 OK, 0 E2 |

Luật quyết định nhóm dùng:
- **Giữ luật trong README và luật gợi ý của `qc_sample`:** lô có một mã lỗi lặp trên hơn 30% mẫu QC thì Rework. Lô đã sửa xong, QC không thấy lỗi lặp, thì Release, kể cả khi bản gốc từng hỏng.
- **lo1, lo3, lo6:** vẫn còn cờ trong `batch_report_sau_sua.json` (L-XY, L-YAW Cyclist, L-Z Cyclist), nhưng QC không thấy lỗi tương ứng (E7, E1, E2) ở box nào. Cờ L-YAW và L-Z Cyclist dựa trên mẫu nhỏ (17 cặp, n=9). Vì vậy nhóm xếp ba lô này là Release.
- **lo5:** box ma (E6) chỉ lặp ở lo5. QC 5 lô còn lại có 0/52 box E6. Đây là lỗi riêng của lô, và phép sửa cả lô (`fix_lot`) không loại được box ma, nên nhóm chọn Rework.
