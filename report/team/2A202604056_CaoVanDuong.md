# Báo cáo cá nhân · Day 25

- MSSV: 2A202604056
- Họ và tên: Cao Văn Dương
- Mã vai: P1 · Điều phối, giữ task CVAT lo1, lo2
- Nhóm: 36 · Lớp L2

## Phần việc

**Lô lo1, lo2 (máy giữ task `D25-36-lo1`, `D25-36-lo2`)**

- Vòng 1: đọc `batch_report.json` của lo1, lo2; kết luận sơ bộ lo1 nghi `L-Z` trên Cyclist, lo2 `L-NONE`; chọn box cần mở theo `audit_plan.md` mục 3.
- Vòng 2: mở 3 box Cyclist lo1 (`pp_id` 339, 658, 231), cả 3 đáy hở ~0,4 m, rồi sửa cả lô `dz −0,38` cho 69 box Cyclist → `ket-qua/lo1_fixed.json`. Mở 2 box Pedestrian lo1 (`pp_id` 683, 430) để kiểm cảnh báo Pedestrian. Mở 3 box lo2 rút ngẫu nhiên (seed 36).
- Vòng 3: xác minh lo1 trên task `D25-36-lo1-fixed` với 2 box Cyclist chưa mở (`pp_id` 523, 400): đáy sát mặt đường.
- Ghi 10 lượt `opened=Y` vào `audit_log.csv` (lo1: 7, lo2: 3) và 1 dòng `fix_log.csv`; thêm 3 dòng "thay đổi" vào `audit_plan.md` mục 5.
- Viết `src/fix_from_report.py`: đọc evidence `L-Z` trong `batch_report.json`, ước lượng `dz` theo hai cách (so đáy tham chiếu và so `ground_z` của các lô sạch), từ chối sửa khi hai cách ngược dấu, gọi lại `fix()` của `scripts/fix_lot.py`.

**Điều phối**

- Điền `TEAM.md`: bảng thành viên, mã vai, chia lô theo 3 vòng cho nhóm 5 người.
- Nhắc giờ theo đồng hồ lab, nhắc chuyển chặng và đổi người giữ lô sau mỗi vòng T4.
- Soát tên và định dạng tệp ở các mốc bằng `python -m labkit --checkpoint …`.
- Việc còn lại theo phân công: đặt tag `lock-d25`, `submit-d25` và ghép `ket-qua/present.pdf`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không trực tiếp làm T1; đọc kết quả trong `ket-qua/prelabel_report.md` của nhóm | — | Dùng mức công sửa đo ở T1 làm mốc khi so phép sửa cả lô ở T4 |
| Lô của tôi ở vòng 1 (lo1, lo2) | lo1 nghi `L-Z` trên Cyclist; Car không lỗi; Pedestrian chưa rõ. lo2 `L-NONE` | lo1 Cyclist trung vị đáy −1,183 m so với tham chiếu −1,56 (n = 69); Car −1,627 (đáy − mặt đất 0,07, ngang lô sạch). lo2 không bị cảnh báo, Car −1,753 | Mở 3 box Cyclist gần (≤ 30 m, ≥ 20 điểm) để đo khoảng hở; mở 3 box lo2 ngẫu nhiên |
| Lô của tôi ở vòng 2 (lo1, lo2) | lo1 xác nhận `L-Z` Cyclist, sửa `dz −0,38`. lo2 `L-NONE`, không sửa | lo1: 3/3 box Cyclist đáy hở ~0,4 m, khớp script (0,377–0,385 m). lo2: 2/3 box đúng, 1 box là xe van gán Car (E4, lỗi lẻ) | Xác minh 2 box khác sau sửa; đưa box lỗi lẻ vào phiếu lỗi |
| Lô của tôi ở vòng 3 (lo1) | Giữ phép sửa | `pp_id` 523 và 400: đáy sát mặt đường; script đáy − mặt đất +0,43 → +0,05 và +0,51 → +0,13 | QC ≥ 8 box mỗi lô trên tệp cuối |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` Pedestrian lo1 là nhầm | 9 box lệch từ −0,73 đến +0,92 m, không cùng chiều; box gần nhiều điểm `pp_id` 683 nằm đúng mặt đất; `pp_id` 430 hở 0,4 m là lỗi lẻ; trung vị bị kéo bởi box ma (`pp_id` 424: 2 điểm, 862: 0 điểm) | Ghi vào `script_note.md`; quy tắc nên so với `ground_z` trên box gần, đủ điểm, không chỉ với đáy tham chiếu |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo2 s01f05 p4 (x 44,59; y 14,27) gán Car nhưng là xe van → E4, mức `chinh` | Lô không bị cảnh báo nên định giữ; mở ra (rút ngẫu nhiên seed 36) thấy xe van, kích thước 4,60 × 2,49 × 2,58 m: rộng và cao vượt Bảng 4.3 của Car (1,7–2,1 và 1,4–2,1 m), nằm trong khoảng Truck | Lỗi lẻ, không làm lo2 hỏng: không sửa cả lô, ghi phiếu lỗi cho đội model (nhầm van thành Car) |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lúc đầu ước lượng độ dịch Cyclist lo1 theo mặt đất chỉ −0,14 m vì tính trên mọi box; box xa hoặc thưa điểm cho `ground_z` kém tin cậy (trung vị +0,03 so với +0,48 trên box gần). Tính lại trên box ≤ 30 m, ≥ 20 điểm thì ra −0,385 m, khớp với cách so đáy tham chiếu (−0,377) và với 3 box mở (~0,4 m). Còn phân vân: box xe van ở lo2 nên ghi E4 (sai class) hay E3 (kích thước ngoài Bảng 4.3 của Car). *(bổ sung "điều tôi bỏ sót" sau khi Coach công bố đáp án ở T7)*

## Dùng AI

Dùng Claude Code chạy script trên máy để tính chỉ số theo class và chọn box cần mở. Chỉ đọc số liệu nhãn và chỉ số tổng hợp (trung vị đáy box, đáy − mặt đất, số điểm trong box), không đưa ảnh camera hay point cloud ra ngoài. Mọi gợi ý được kiểm lại bằng cách mở box trong CVAT: 3/3 box xác nhận độ dịch, 2/2 box xác minh sau sửa, 2 box Pedestrian bác bỏ cảnh báo.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi cả lô lặp cùng chiều và cùng độ lớn trên cả một class, nên sửa được bằng một phép biến đổi chung; lỗi một box chỉ xuất hiện lẻ, không cùng chiều. Ví dụ `L-Z` ở lo1: 69 box Cyclist có trung vị đáy −1,183 m so với tham chiếu −1,56 m; trên box ≤ 30 m và ≥ 20 điểm, đáy cao hơn mặt đất quanh box +0,48 m trong khi các lô sạch lo2, lo3, lo5 chỉ +0,09 đến +0,12 m; 3/3 box mở hở ~0,4 m. Ngược lại, Pedestrian lo1 có `pp_id` 430 hở 0,4 m nhưng `pp_id` 683 nằm đúng mặt đất và 9 box lệch không cùng chiều (−0,73 đến +0,92 m), nên 430 là lỗi một box (E2), không phải lỗi cả lô.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ khi chỉ số về trong ngưỡng và khớp các lô sạch, đồng thời box chưa từng mở cũng đúng. Sau `dz −0,38` cho Cyclist lo1: trung vị đáy −1,183 → −1,563 m (tham chiếu −1,56); đáy − mặt đất +0,481 → +0,101 m (lô sạch 0,09–0,12). Xác minh trên 2 box khác với 3 box đã dùng để đo (`pp_id` 523 và 400) trong task `D25-36-lo1-fixed`: đáy sát mặt đường, không chìm. Nếu chỉ số xấu đi, hoặc box xác minh chìm dưới mặt đường hay vẫn hở ≥ 0,3 m, thì hoàn tác và đưa bản thử ra khỏi `ket-qua/`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold** vì mẫu QC dưới 8 box không đủ để kết luận, xem hết 7 box và giữ Hold đến lúc nộp. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` (Hold bắt buộc có), và ghi số thực tế cùng seed vào `ket-qua/decision.md`.
