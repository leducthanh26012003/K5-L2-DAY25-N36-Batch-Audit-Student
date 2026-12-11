# Bàn giao lo1, lo2 · Nhóm 36

Người làm: P1. Máy giữ task CVAT `D25-36-lo1`, `D25-36-lo2` và task xem bản sửa `D25-36-lo1-fixed`. Chỉ xét box trong bán kính ngang 50 m.

## Kết luận

| Lô | Mã | Phép sửa | `final_file` | Quyết định dự kiến |
| --- | --- | --- | --- | --- |
| lo1 | `L-Z` (Cyclist) | `dz −0,38` cho 69 box Cyclist; Car, Pedestrian giữ nguyên | `lo1_fixed.json` | Release nếu QC không thấy lỗi lặp |
| lo2 | `L-NONE` | Không | `""` (giữ pre-label gốc) | Release nếu QC không thấy lỗi lặp |

## lo1

**Bằng chứng `L-Z` Cyclist**

- Script: trung vị đáy Cyclist −1,183 m so với tham chiếu −1,56 m (n = 69) → `dz` −0,377.
- Đáy − mặt đất (`ctx.ground_z`) trên box ≤ 30 m, ≥ 20 điểm: lo1 +0,48 m; lô sạch lo2 +0,12, lo3 +0,10, lo5 +0,09 → `dz` −0,385.
- Vòng 2: mở `pp_id` 339 (s01f29 p37), 658 (s05f39 p24), 231 (s03f49 p3): cả 3 đáy hở ~0,4 m ở view Side.
- Car không lỗi: trung vị đáy −1,627 m, đáy − mặt đất +0,11 trên box gần, ngang các lô sạch.

**Sửa và xác minh**

| Chỉ số Cyclist lo1 | Trước | Sau |
| --- | ---: | ---: |
| Trung vị đáy box (m) | −1,183 | −1,563 |
| Trung vị đáy − mặt đất (m) | +0,481 | +0,101 |

- Vòng 3 trên task `D25-36-lo1-fixed`: `pp_id` 523 (s01f59 p39) và 400 (s03f49 p42) đáy sát mặt đường → giữ phép sửa.
- Lệnh tái tạo: `python src/fix_from_report.py ket-qua/batch_report.json --lots lo1 --dz Cyclist=-0.38 --out-dir ket-qua`.

**Cảnh báo script còn lại: `L-Z` Pedestrian là nhầm**

`batch_report_sau_sua.json` vẫn gắn cờ lo1 vì Pedestrian (trung vị đáy −1,14 so với −1,46, n = 9). Không sửa vì:

- 9 box lệch từ −0,73 đến +0,92 m so với mặt đất, không cùng chiều; so với tham chiếu thì cao, so với mặt đất thì không — hai cách đo ngược dấu.
- Mở `pp_id` 683 (s05f39 p38, 13 m, 40 điểm): nằm đúng mặt đất. Mở `pp_id` 430 (s01f59 p17): hở 0,4 m → lỗi lẻ E2.

## lo2

- Script không cảnh báo; Car trung vị đáy −1,753 m (tham chiếu −1,74).
- 3 box rút ngẫu nhiên, seed 36, trong 114 box: s01f44 p27 (Car, xe thật, 5 điểm ở 38 m) OK; s01f05 p10 (Car) OK; s01f05 p4 (Car 4,60 × 2,49 × 2,58) là xe van → E4 lẻ.
- lo2 **không có `pp_id`**: tìm box trong CVAT theo frame và tọa độ x, y (cả khi QC).

## Lỗi lẻ cho phiếu lỗi (P5)

| Lô | Box | Class | Mã | Ghi chú |
| --- | --- | --- | --- | --- |
| lo1 | s01f59 p17 · `pp_id` 430 | Pedestrian | E2 | Đáy hở ~0,4 m (đã mở) |
| lo1 | s05f39 p43 · `pp_id` 424 | Pedestrian | E6? | 2 điểm LiDAR trong box, chưa mở |
| lo1 | s03f21 p2 · `pp_id` 862 | Pedestrian | E6? | 0 điểm LiDAR trong box, chưa mở |
| lo1 | s03f21 p19 · `pp_id` 309 | Cyclist | E2 | Đáy hở +1,67 m trước sửa (+1,29 sau sửa), chưa mở |
| lo2 | s01f05 p4 · x 44,59 y 14,27 | Car | E4 | Xe van gán Car; rộng/cao ngoài Bảng 4.3 Car (đã mở) |

## Ngân sách và tệp

- 10 lượt `opened=Y` (lo1: 7 = 3 vòng 2 + 2 Pedestrian + 2 vòng 3; lo2: 3). lo1 vượt 6 lượt đã chia 1 lượt, lấy từ dự phòng chung, đã ghi dòng "thay đổi" trong `audit_plan.md`.
- Tệp: `ket-qua/lo1_fixed.json`, `ket-qua/audit_log.csv` (10 dòng), `ket-qua/fix_log.csv` (1 dòng), `src/fix_from_report.py`.
