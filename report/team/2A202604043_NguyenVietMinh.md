# Báo cáo cá nhân · Day 25

- MSSV: 2A202604043
- Họ và tên: Nguyễn Viết Minh
- Mã vai: P3 · Script (`batch_checks.py`, `fix_lot.py`), máy chung giữ đủ 6 lô, giữ task CVAT lo4
- Nhóm: 36 · Lớp L2

## Phần việc

**Script (T3)**

- Viết 5 rule cả lô trong `src/batch_checks.py`: `batch_rule_base` (L-Z), `batch_rule_size` (L-SIZE), `batch_rule_xy` (L-XY), `batch_rule_yaw` (L-YAW), `batch_rule_ecode` (tỉ lệ cờ E2/E3/E6). Mỗi rule tính theo class trong từng lô và chỉ cảnh báo khi vừa vượt ngưỡng của `audit_plan.md` vừa lệch rõ so với trung vị cùng class ở các lô còn lại.
- Xuất `ket-qua/batch_report.json`, `ket-qua/flags.csv`, viết `ket-qua/script_note.md`. Sau sửa chạy lại `--fixed` ra `ket-qua/batch_report_sau_sua.json` trên máy chung, đủ các file sửa lo1, lo4, lo6.
- Sửa `batch_rule_base` sau khi P1 mở box lo1: đo đáy − mặt đất trên box ≤ 30 m có ≥ 20 điểm, vì bản đầu tính trên mọi box và bỏ sót L-Z Cyclist lo1 (+0,21 m mọi box, +0,48 m box gần). Ghi dòng "thay đổi 23:53" trong `audit_plan.md`.

**lo4 (task trên máy tôi)**

- Sửa cả lô bằng `scripts/fix_lot.py --class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base` → `ket-qua/lo4_fixed.json`, ghi 1 dòng `fix_log.csv`. Tạo task xem bản sửa `D25-36FIX-lo4` (task 7).
- Mở 8 box lo4: 5 box Car kiểm phép sửa, 3 box Cyclist kiểm cờ L-Z mới. Quyết định không sửa Cyclist.

**Mở box các lô khác**

- lo3 vòng 2: 8 box (1 OK, 1 E7, 3 E5 thiếu box, 1 E6 box trên xe ego, 2 E4 sai class).
- lo2 vòng 3: 2 box rút ngẫu nhiên seed 36 (khác 3 box vòng 2 của P1), cả 2 OK.
- Tổng của tôi: 18 lượt `opened=Y` (lo3 8, lo4 8, lo2 2) trong 32/40 lượt của nhóm.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không trực tiếp làm T1; đọc `ket-qua/prelabel_report.md` của P2 | — | Dùng công sửa đo ở T1 làm mốc so với phép sửa cả lô |
| Lô của tôi ở vòng 1 (lo4) | lo4 nghi `L-SIZE` trên Car | Car 3,54 × 1,49 × 1,27 m, bằng 0,877 / 0,856 / 0,852 lần lô khác (4,04 × 1,74 × 1,50 m); 0% box trong Bảng 4.3 so với 57%; Cyclist không co (1,01 / 0,98 / 1,01) | Sửa cả class Car ×1,16 giữ đáy (đáy − mặt đất +0,09 m, như lô khác), rồi mở box kiểm |
| Lô của tôi ở vòng 2 (lo3) | lo3 không có lỗi cả lô theo script, nhưng có nhiều lỗi lẻ | Script không cờ lo3; 8 box mở có 1 E7, 3 E5, 1 E6, 2 E4; box E6 `pp_id` 241 cách tâm 1,4 m là chính xe ego | Script không kiểm class; báo P2 cân nhắc lỗi sai class khi chẩn đoán lo3; đưa box trên xe ego vào phiếu lỗi (có ở gần như mọi frame của 6 lô) |
| Lô của tôi ở vòng 3 (lo2; lo1 do P1 xác minh) | lo2 không có lỗi cả lô | 2/2 box rút ngẫu nhiên OK (s05f28 p18 Cyclist, p16 Car) | lo2 không có `pp_id`/`pp_score` ở cả 145 box, có thể khác nguồn |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` Cyclist lo4 (+0,40 m trên 20 box gần) | 3 box lệch nhất ở 3 frame: `pp_id` 647 script +0,83 m nhưng đáy sát mặt đất; 817 đáy hở rõ; 554 script +0,61 m nhưng đáy chìm. Chỉ 1/3 box xác nhận | Không sửa. `ground_z` có thể lấy nhầm mặt đường thấp hơn khi người đi xe đạp đứng trên vỉa hè; ghi vào `script_note.md` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo3 s01f33 p15 (`pp_id` 45) gán Car nhưng không phải Car → E4, mức `nang` | lo3 không bị script cờ nên định giữ; mở ra (rút ngẫu nhiên seed 36) thì vật không phải Car | Lỗi lẻ; ghi phiếu lỗi cho đội model, không sửa cả lô |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: tôi đổi quyết định với Cyclist lo4. Script (bản đo trên box gần) cờ `L-Z` và gợi ý dz −0,29 m, nhưng sau khi mở 3 box chỉ 1/3 hở, 1/3 sát đất, 1/3 chìm, nên tôi không áp phép sửa; nếu áp, box 647 và 554 sẽ chìm thêm. Còn phân vân với phép sửa Car ×1,16: 4/5 box Car mở sau sửa vẫn hơi nhỏ hơn đám điểm. Tôi giữ ×1,16 vì Car lo4 sau sửa (4,11 m) đã bằng 5 lô khác (4,04 m), và Car ở cả 6 lô đều ngắn hơn Car điển hình 4,42 m (0,91 lần), nên phần còn nhỏ giống lỗi chung của model hơn là lỗi riêng của lo4.

Điều tôi bỏ sót: nhóm không có T7–T8 nên chưa có đáp án để đối chiếu. Khi tự rà lại, tôi thấy 3 chỗ phần script của mình có thể đã bỏ sót.
- Bản đầu của `batch_rule_base` bỏ sót `L-Z` Cyclist lo1: tính trên mọi box chỉ ra +0,21 m, tính trên box gần mới ra +0,48 m. Tôi chỉ sửa được sau khi P1 mở box.
- Cờ `L-XY` lo1 (lệch 0,37 m) không được mở box kiểm.
- Script không kiểm class, nên 2/3 box ngẫu nhiên lo3 sai class (E4) chỉ lộ ra khi mở box.

## Dùng AI

Dùng Claude Code trên máy để viết và chạy `batch_checks.py`, chạy `fix_lot.py`, tạo task CVAT, rút box cần mở và ghi nhật ký. Chỉ đưa số liệu nhãn và chỉ số tổng hợp (kích thước, đáy − mặt đất, số điểm trong box), không đưa ảnh camera hay point cloud ra ngoài. Mọi kết quả mở box do tôi tự xem trong CVAT rồi báo lại; gợi ý của script được kiểm bằng box mở: 3 box Cyclist lo4 đã bác bỏ một cảnh báo của script. Phần chữ của báo cáo này, kể cả exit ticket, do Claude soạn theo các lựa chọn và quan sát của tôi; tôi đã đọc lại.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi cả lô lặp cùng chiều, cùng độ lớn trên cả một class, nên sửa được bằng một phép biến đổi chung; lỗi một box chỉ xuất hiện lẻ, không cùng chiều. Ví dụ `L-SIZE` ở lo4: 135 box Car có trung vị 3,54 × 1,49 × 1,27 m, bằng 0,877 / 0,856 / 0,852 lần trung vị Car của 5 lô còn lại (4,04 × 1,74 × 1,50 m); cả ba tỉ số cùng chiều và 0% box nằm trong Bảng 4.3, trong khi các lô khác là 57%. Ngược lại, ở Cyclist lo4 thì `pp_id` 817 có đáy hở rõ, nhưng 647 sát mặt đất và 554 chìm: các box lệch không cùng chiều, nên 817 là lỗi một box (E2), không phải lỗi cả lô.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ khi chỉ số về khớp các lô khác và box chưa từng mở không cho thấy phép sửa làm tệ hơn. Sau ×1,16 cho Car lo4: trung vị 3,54 × 1,49 × 1,27 → 4,11 × 1,72 × 1,48 m (lô khác 4,04 × 1,74 × 1,50), tỉ lệ trong Bảng 4.3 0% → 53% (lô khác 57%), hết cờ `L-SIZE`. Tôi xác minh trên 2 box Car khác với 3 box đã xem (`pp_id` 977 và 185, task 7): box không to quá, chỉ còn hơi nhỏ, cùng mức ngắn chung của Car ở 6 lô, nên giữ. Ngược lại, tôi không áp dz −0,29 cho Cyclist lo4 vì chỉ 1/3 box mở xác nhận; nếu đã áp mà box xác minh chìm dưới mặt đường hoặc chỉ số xấu đi thì hoàn tác và đưa bản thử ra khỏi `ket-qua/`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold**, vì dưới 8 box thì mẫu QC không đủ để kết luận. Nhóm xem hết 7 box và giữ Hold đến lúc nộp. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` (Hold bắt buộc có), và ghi số thực tế cùng seed vào `ket-qua/decision.md`.
