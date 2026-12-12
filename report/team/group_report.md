# Báo cáo nhóm · Day 25

- **Mã nhóm:** 36 · Lớp L2 · 5 thành viên
- **Phân công:** [TEAM.md](../../TEAM.md)

  | Mã vai | Người | Việc chính |
  |---|---|---|
  | P1 | Cao Văn Dương | Điều phối |
  | P2 | Lê Đức Thanh | Hướng dẫn và chẩn đoán |
  | P3 | Nguyễn Viết Minh | Script, giữ máy chung |
  | P4 | Phạm Quang Huy | QC |
  | P5 | Phạm Trần Anh | Nhật ký và phiếu lỗi |

- **Dẫn chứng:** [ket-qua/](../../ket-qua/)
- **Ngân sách:** 37/40 lượt `opened=Y` ([audit_log.csv](../../ket-qua/audit_log.csv), `scripts/audit_report.py`). QC 60 box, seed `36` ([qc.csv](../../ket-qua/qc.csv)).

## 1. Kết quả 6 batch

| Batch | Chẩn đoán ban đầu (`batch_report.json`) | Phép sửa giữ lại (`fix_log.csv`) | Sau sửa (`batch_report_sau_sua.json`) | QC (seed 36) | Quyết định |
|---|---|---|---|---|---|
| lo1 | L-Z Cyclist: đáy − mặt đất +0,481 m (lô khác +0,116 m, n=40). Thêm cờ L-XY | Cyclist `dz −0,38` (69 box) → `lo1_fixed.json` | Cyclist +0,101 m, hết L-Z. Còn cờ L-XY (tâm lệch 0,37 m) | 12/12 OK | Release |
| lo2 | Không lỗi cả lô: Car đáy −1,753 m (tham chiếu −1,74). Cờ ecode chỉ từ Cyclist E3 | Không | Không đổi | 9/9 OK | Release |
| lo3 | L-NONE | Không | Cờ L-YAW Cyclist 41% so với 20%, chỉ 17 cặp | 12/12 OK | Release |
| lo4 | L-SIZE Car: 3,54 × 1,49 × 1,27 m = 0,86 lần lô khác, 0% trong Bảng 4.3 | Car ×1,16, giữ đáy (135 box) → `lo4_fixed.json` | 4,11 × 1,72 × 1,48 m, 53% trong Bảng 4.3, hết L-SIZE | 11/11 OK | Release |
| lo5 | Car và Cyclist không cờ. Cờ L-Z/L-SIZE chỉ ở Pedestrian (n=10) | Không (giữ pre-label) | Không đổi | 3 OK, **5 E6 nặng** (62,5%) | **Rework** (model) |
| lo6 | L-Z mọi class: Car +0,526 m, Cyclist +0,844 m (lô khác +0,10 / +0,116 m) | dz Car −0,51, Cyclist −0,67, Pedestrian −0,608 → `lo6_fixed.json` | Car +0,052 m (đạt). Cyclist −0,252 m (n=9) còn cờ | 8/8 OK | Release |

Quyết định và luật áp dụng ghi ở [decision.md](../../ket-qua/decision.md) và [diagnosis.json](../../ket-qua/diagnosis.json):
- Lô có một mã lỗi lặp trên hơn 30% mẫu QC → **Rework**.
- Lô đã sửa xong và QC không thấy lỗi lặp → **Release**.

## 2. Lỗi model

Chi tiết ở [model_defect_report.md](../../ket-qua/model_defect_report.md) và 4 phiếu lỗi [TK-501](../../ket-qua/tickets/TK-501.md) đến [TK-504](../../ket-qua/tickets/TK-504.md).

- **Lỗi hệ thống theo lô:**
  - Đáy box nổi cao: lo6 mọi class, lo1 Cyclist (TK-503).
  - Box Car nhỏ đều khoảng 14% ở lo4 (TK-504).
- **Lỗi lẻ lặp nhiều:** box ma (E6) ôm cây, bụi, lề đường (TK-501) và nằm trên chính xe thu dữ liệu (TK-502). Trong mẫu QC, lỗi này chỉ lặp ở lo5.
- **So với Day 24** (T1, [prelabel_report.md](../../ket-qua/prelabel_report.md)): sửa pre-label tốn công 6,5 so với 12 nếu vẽ từ đầu, tiết kiệm 46%. Model cũng làm Car hẹp chiều rộng và tạo box ma ở Cyclist/Pedestrian, giống điểm yếu đã thấy ở Day 24.

## 3. Quy trình và điều nhóm làm sai

- **Sửa tay thay cho sửa cả lô.** Ở lo3, lo5 và lo6, người giữ task đã sửa tay từng box trong CVAT:
  - lo3: xóa 112/183 box, ghi 150 lượt mở.
  - lo5: xóa 112/182 box.
  - lo6: còn 72/192 box.

  Bản sửa tay của lo3 đã được hoàn tác trên git (commit `d9ef0fd`). lo5 bỏ bản sửa tay và giữ pre-label. lo6 vẫn dùng bản có sửa tay, mà nhật ký chỉ ghi 2 lượt mở. Đây là điểm yếu nhất của bài.
- **Thay đổi so với kế hoạch** đều ghi trong mục 5 của [audit_plan.md](../../ket-qua/audit_plan.md):
  - lo3 dùng 10 lượt và lo4 dùng 8 lượt, cả hai vượt mức 6 của lô, phần dư lấy từ dự phòng chung.
  - Luật `batch_rule_base` đổi sang đo trên box gần.
  - Tổng cuối là 37/40.
- **Cảnh báo của script bị bác bằng mở box:**
  - L-Z Pedestrian lo1: 9 box lệch không cùng chiều.
  - L-Z Cyclist lo4: chỉ 1/3 box mở xác nhận.
- **Cờ còn lại chưa kiểm bằng mở box:** L-XY lo1, L-YAW Cyclist lo3, L-Z Cyclist lo6 (hạ quá tay). Nhóm chọn Release vì QC không thấy E7, E1 hay E2 ở các lô này. Đây là chỗ dễ bị chất vấn khi phản biện.

## 4. Kết luận sau phản biện và điều nhóm bỏ sót

- **Phản biện:** nhóm không thuyết trình và không có lượt phản biện T8. Nhóm chưa nhận đáp án lỗi thật của từng lô, nên mục này chưa đối chiếu được lô nào chẩn đoán đúng hay sai.
- **Quyết định:** giữ nguyên `diagnosis.json` ở tag `lock-d25` (5 Release, 1 Rework), không có `verdict_revised.json`.
- **Điều nhóm có thể đã bỏ sót** (tự rà trước khi có đáp án, theo số liệu trong repo):
  - **lo1 · cờ L-XY chưa kiểm.** Tâm box lệch 0,37 m (Car) và 0,36 m (Cyclist) so với các lô khác, cùng một hướng, trong cả `batch_report.json` lẫn `batch_report_sau_sua.json`. Không có box nào được mở để kiểm cờ này. QC 12/12 OK, nhưng QC không đo độ lệch tâm.
  - **lo3 · ghi `L-YAW` dù 0 box mở xác nhận.** Cờ chỉ có trong báo cáo sau sửa: 41,2% Cyclist ngược đầu so với 20% ở lô khác, trên 17 cặp. Mục 4 của kế hoạch đòi ≥ 2/3 box mở xác nhận, và `script_note.md` đã xếp cờ này vào cảnh báo nhầm. Nếu lo3 không có lỗi cả lô, mã này làm lô mất điểm chẩn đoán.
  - **lo5 · mã `L-NONE` nhưng quyết định Rework.** Box ma lặp trên 5/8 box QC, chỉ ở lo5 (5 lô còn lại 0/52). Một lỗi lặp chỉ có ở một lô gần với `L-OTHER` hơn `L-NONE`. Nguyên nhân gốc ghi `model`, nhưng README chỉ coi là lỗi model khi các lô khác cùng model cũng lệch như vậy.
  - **lo6 · chưa xác minh sau sửa.** Cyclist còn đáy − mặt đất −0,252 m (chỉ 9 box) và chưa có 2 box xác minh vòng 3. Bản cuối là bản sửa tay, còn 72/192 box, nhưng nhật ký chỉ có 2 lượt mở.
  - **Script không kiểm class.** Trong box mở ngẫu nhiên có 2/3 box lo3 và 1/3 box lo2 sai class (E4). Lỗi này chỉ bắt được khi mở box.
- **Khi có đáp án:** đối chiếu từng lô, ghi quyết định giữ hay đổi kèm số liệu. Nếu đổi thì thêm `ket-qua/verdict_revised.json`, và với Hold hoặc Rework phải điền `root_cause`.
