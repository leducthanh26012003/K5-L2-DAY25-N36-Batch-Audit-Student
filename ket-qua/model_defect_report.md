# Báo cáo lỗi model · Nhóm 36

## 1. Tóm tắt

Script phát hiện 3 lô có lỗi cả lô rõ:
- **lo6 (L-Z):** đáy box Car nổi +0,53 m, Cyclist +0,84 m so với mặt đất.
- **lo4 (L-SIZE):** Car nhỏ đều khoảng 14% ở cả ba chiều.
- **lo1 (L-Z):** đáy box Cyclist nổi +0,48 m.

Cả ba lô đã được sửa cả lô bằng `fix_lot`:
- lo1: Cyclist `dz −0,38`.
- lo4: Car ×1,16.
- lo6: dz theo từng class.

Sau sửa, lo1 và lo4 hết cờ chính, Car của lo6 đạt. Riêng Cyclist lo6 bị hạ quá tay (−0,25 m).

Lỗi lẻ phổ biến nhất là **box ma (E6)** ôm cây, bụi, lề đường hoặc chính xe thu dữ liệu. Lỗi này có ở lo3, lo5, và ở các lô bị xóa nhiều khi sửa tay (lo3, lo5, lo6). Trong mẫu QC ngẫu nhiên, lỗi này chỉ lặp ở lo5 (5/8 box), các lô khác 0/52 box, nên lo5 được xếp Rework (TK-501, TK-502).

Còn 2 cờ chưa kiểm bằng mở box: L-XY ở lo1 (tâm lệch ~0,37 m) và L-YAW Cyclist ở lo3 (17 cặp).

## 2. Lỗi theo class × khoảng cách × batch

Số box bị script cờ ít nhất một mã E (E2 / E3 / E6) trên tổng số box của pre-label gốc, trong 50 m.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 | 22/55 | 24/57 | `flags.csv` |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | `flags.csv` |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 | `flags.csv` |
| lo2 | Car | 1/17 | 3/17 | 4/27 | `flags.csv` |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | `flags.csv` |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | `flags.csv` |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | `flags.csv` |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | `flags.csv` |
| lo3 | Car | 4/31 | 6/43 | 23/64 | `flags.csv` |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | `flags.csv` |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | `flags.csv` |
| lo4 | Car | 17/28 | 24/51 | 24/56 | `flags.csv` |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | `flags.csv` |
| lo4 | Pedestrian | 0/0 | 0/2 | 2/3 | `flags.csv` |
| lo5 | Car | 8/29 | 17/36 | 16/58 | `flags.csv` |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | `flags.csv` |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | `flags.csv` |
| lo6 | Car | 29/32 | 32/51 | 32/45 | `flags.csv` |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | `flags.csv` |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 | `flags.csv` |

Đọc bảng:
- lo6 bị cờ ở hầu hết box gần (Car 29/32, Cyclist 9/9 dưới 15 m), khớp với L-Z cả lô.
- lo4 Car bị cờ đều ở mọi khoảng cách, khớp với L-SIZE.
- lo2 sạch nhất: Car 8/61.
- Với lo2 và lo3 Car, tỉ lệ cờ tăng theo khoảng cách (lo3: 13% → 14% → 36%). Đây là kiểu lỗi chung của model ở xa, ít điểm, không phải lỗi riêng của lô.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | model | Cyclist đáy − mặt đất +0,481 m so với +0,116 m ở lô khác; 3/3 box mở hở ~0,4 m. Car không lệch, nên lỗi theo class của model, không phải lệch cảm biến |
| lo2 | — (không lỗi cả lô) | Car đáy −1,753 m (tham chiếu −1,74); 5 box mở: 4 OK, 1 E4 lẻ |
| lo3 | model | Không lỗi cả lô ở `batch_report.json`; 3/3 box ngẫu nhiên lỗi lẻ (1 E6 trên xe ego, 2 E4) |
| lo4 | model | Car nhỏ đều 0,86 lần ở cả 3 chiều, đáy đúng; lỗi tỉ lệ kích thước toàn cục (TK-504) |
| lo5 | model | QC 5/8 box E6 (box ma trên cây, bụi); 5 box Car trên chính xe ego (TK-501, TK-502) |
| lo6 | model (lỗi gốc), quy trình (bản sửa) | Mọi class nổi cùng chiều +0,5–0,9 m (TK-503). Bản sửa hạ Cyclist quá tay (−0,25 m) và bỏ 120/192 box mà chỉ ghi 2 lượt mở |

## 4. So với Day 24

- **Lỗi người ở Day 24** (T1, `prelabel_report.md`, frame s01f28) chủ yếu là kích thước: hai lượt sửa khác nhau vẫn lệch ở 6 box "sửa", công 4,3.
- **Lỗi model giống lỗi người ở một điểm:** Car hẹp chiều rộng. Ở T1, 5/11 box Car phải nới quá 0,2 m. Ở lo4, Car nhỏ đều mọi chiều.
- **Khác lỗi người:**
  - Model sinh **box ma**. Ở T1, 7/7 box Cyclist/Pedestrian bị xóa. Ở lo5, QC thấy 5/8 box ma. Người gán không vẽ box cho vật không có.
  - Model **nổi đáy cả lô** (lo6), kiểu lỗi hệ thống mà người gán không mắc.
- **Lỗi lớp và hướng:** model gán Truck thành Car ngược đầu (T1 p13) và gán xe van thành Car (lo2 s01f05 p4). Đây cũng là chỗ `checks.py` của Day 24 bỏ sót.

## 5. Chưa xem

- **lo1 L-XY:** vector tâm Car (−0,42; +0,18) m, Cyclist (−0,15; +0,33) m, lệch ~0,37 m so với lô khác. Chưa mở box nào để xác nhận vì ngân sách còn 3 lượt.
- **lo3 L-YAW Cyclist:** 41% ngược hướng so với 20% ở lô khác, nhưng chỉ 17 cặp. Chưa mở box.
- **QC đã xong (seed 36, 60 box):** 55 OK, 5 E6, tất cả ở lo5. Như vậy box ma chỉ lặp ở lo5 trong mẫu QC; các lô khác có E6 lẻ khi mở box có chủ đích (lo3 s03f45 p28), không lặp trong mẫu ngẫu nhiên.
- **Pedestrian ở mọi lô:** chỉ 5–13 box mỗi lô, không đủ để kết luận lỗi cả lô.
- **Truck và Bus:** chỉ có ở lo2 (8 và 2 box) và lo6 sau sửa (3 Bus), chưa xem.
