# Báo cáo cá nhân · Day 25

- **Họ và tên:** Phạm Trần Anh
- **MSSV:** 2A202604057
- **Mã vai:** P5
- **Nhóm:** 36 · **Lớp:** L2
- **Lô giữ trên máy cá nhân:** lo6, CVAT task 32, job 31.
- **Nguồn đối chiếu:** repo `leducthanh26012003/K5-L2-DAY25-N36-Batch-Audit`, commit `3b59018` tại thời điểm viết.

## 1. Phần việc cá nhân

Theo [TEAM.md](../../TEAM.md), tôi giữ task lo6 và được phân công tổng hợp nhật ký, ngân sách mở box, báo cáo lỗi model và phiếu lỗi. Phần việc trực tiếp được thể hiện trong hồ sơ là đọc cảnh báo lo6, chạy phép dịch Z theo class, chỉnh cuboid trong CVAT, xuất nhãn và chuẩn bị dữ liệu bàn giao.

Tôi dùng script hỗ trợ cập nhật các cuboid của task 32, sau đó sửa tay và lưu trên CVAT. Bản cuối được xuất từ job 31 vào [lo6_fixed.json](../../ket-qua/lo6_fixed.json), có đủ 6 frame và 72 cuboid. Theo đối chiếu lúc bàn giao, class và hình học của 72 cuboid khớp CSV xuất từ CVAT.

Tôi đóng góp các dòng lo6 trong [fix_log.csv](../../ket-qua/fix_log.csv), [audit_log.csv](../../ket-qua/audit_log.csv) và [tài liệu bàn giao](lo6_handover.md). Các thành viên phối hợp hoàn thiện phần chung; tôi không nhận là người trực tiếp đo T1, viết script kiểm tra cả nhóm hoặc viết tất cả phiếu lỗi.

## 2. Chẩn đoán và sửa lo6

### Dấu hiệu ban đầu

Starter cảnh báo `L-Z` vì trung vị đáy box cao hơn các mốc tham chiếu. Tôi dùng độ lệch đó để chọn mức dịch thử. Script hoàn thiện của nhóm tại [batch_report.json](../../ket-qua/batch_report.json) bổ sung phép đo với mặt đất cục bộ:

| Class | Trung vị đáy ban đầu (m) | Đáy tham chiếu (m) | Đáy − mặt đất cục bộ (m) | Các lô khác (m) |
| --- | ---: | ---: | ---: | ---: |
| Car | −1,230 | −1,740 | +0,526 trên 73 box gần | +0,100 |
| Cyclist | −0,890 | −1,560 | +0,844 trên 38 box gần | +0,116 |
| Pedestrian | −0,852 | −1,460 | Chỉ có 5 box, quy tắc mới ghi ít mẫu | — |

Bằng chứng mạnh hơn cho L-Z nằm ở Car và Cyclist. Riêng Pedestrian, trung vị của 5 box chưa đủ xác nhận lỗi cả class.

### Các phép sửa đã thực hiện

Theo `fix_log.csv`, tôi dịch Z riêng từng class:

| Class | Tham số | Số box hiện diện lúc chạy |
| --- | ---: | ---: |
| Car | `dz = −0,51 m` | 127 |
| Cyclist | `dz = −0,67 m` | 59 |
| Pedestrian | `dz = −0,608 m` | 5 |

Số Car được script cập nhật là 127, không phải toàn bộ 128 Car của pre-label gốc. Các tham số ban đầu dựa trên mốc tham chiếu, chưa phải đo trực tiếp khoảng cách tới mặt đường của từng vật.

Tôi tiếp tục chỉnh tay rồi xuất lại nhãn. Hai Bus sửa gần nhất có bằng chứng trước/sau:

| Frame | Box bản cuối | pp_id | Đáy trước sửa Bus (m) | Đáy sau sửa Bus (m) |
| --- | --- | --- | ---: | ---: |
| s03f57 | p11 | CVAT-4016 | +0,106 | −1,921 |
| s05f41 | p10 | CVAT-4018 | +0,901 | −1,786 |

Đây là thay đổi hình học xác nhận được giữa hai bản xuất, chưa tự chứng minh box đã đúng với vật thật. Bản cuối gồm 56 Car, 10 Cyclist, 3 Pedestrian và 3 Bus, tổng 72 box so với 192 box gốc. Có thao tác sửa tay, thêm/xóa hoặc vẽ lại; không thể suy rằng mọi box bị loại đều là box ma.

### Kết quả sau sửa

Starter trên máy cá nhân từng trả `L-NONE`. Tuy nhiên, [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) hiện tại dùng quy tắc hoàn thiện và **vẫn cảnh báo L-Z ở Cyclist lo6**:

| Chỉ số | Trước sửa | Bản cuối |
| --- | ---: | ---: |
| Car: trung vị đáy − mặt đất | +0,526 m, n=73 | +0,052 m, n=34 |
| Cyclist: trung vị đáy − mặt đất | +0,844 m, n=38 | −0,252 m, n=9 |

Car cải thiện rõ; Cyclist đổi chiều sang âm, cho thấy nguy cơ hạ quá tay. Tập box trước/sau khác nhau do sửa tay, nên không quy toàn bộ mức thay đổi cho riêng phép dịch Z.

## 3. QC, quyết định và nhật ký

[qc.csv](../../ket-qua/qc.csv) hiện ghi 8 dòng lo6 mang mã người kiểm P5, tất cả `OK`, không ghi mức lỗi. Seed là chuỗi `36`. Cả 8 dòng khớp class, ID và mã băm hình học của bản lo6 cuối:

| Frame | box_id | Class | Kết quả ghi trong QC |
| --- | --- | --- | --- |
| s01f43 | p2 | Car | OK |
| s01f43 | p11 | Cyclist | OK |
| s01f43 | p12 | Cyclist | OK |
| s01f56 | p13 | Car | OK |
| s02f34 | p7 | Car | OK |
| s03f57 | p5 | Car | OK |
| s04f47 | p6 | Car | OK |
| s05f41 | p5 | Car | OK |

Đây là kết quả quan sát được ghi trong hồ sơ nhóm, không phải AI kiểm lại hình ảnh. Mẫu có 6 Car và 2 Cyclist, không có Bus hay Pedestrian; vì vậy không coi 8 dòng này là bằng chứng đã kiểm đủ từng class hoặc hai Bus vừa sửa.

Nhóm chọn **Release** cho lo6 trong [decision.md](../../ket-qua/decision.md) và [diagnosis.json](../../ket-qua/diagnosis.json), dựa trên QC không ghi lỗi lặp. Tôi ghi nhận quyết định đó, đồng thời nêu rõ giới hạn: Cyclist còn cảnh báo và chưa có hai box xác minh vòng 3 được ghi riêng trong nhật ký.

`audit_log.csv` hiện có 37 dòng `opened=Y` cho toàn nhóm, riêng lo6 có 2 dòng hồi cứu sửa Bus. **Đó là số lượt đã ghi nhận, chưa đủ chứng minh lượt thực tế của lo6 hoặc cả nhóm không vượt ngân sách**, vì tôi còn các thao tác sửa tay chưa được ghi đầy đủ. Tạo task mới, làm lại hoặc hoàn tác nhãn không xóa các lượt đã mở trước đó.

Tôi phân biệt: chạy script/xuất nhãn không tốn lượt; mở box điều tra, sửa và xác minh có tính lượt; QC T6 theo mẫu được tính riêng. Bài học của tôi là ghi ngay mỗi lần thao tác, không đợi tới lúc bàn giao mới hồi cứu.

## 4. Phiếu cá nhân và bài học

Theo phân công nhóm 5 người, P5 phụ trách lo6 ở vòng 1, lo5 ở vòng 2 và lo4 ở vòng 3. Dưới đây là phần nhận xét theo từng vòng, đối chiếu với hồ sơ cuối của nhóm. Các kết quả mở box do thành viên khác ghi được nêu rõ nguồn, không coi là lượt quan sát trực tiếp của tôi.

| Phần | Kết luận của tôi | Dấu hiệu và bằng chứng | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label có thể tiết kiệm công, nhưng vẫn cần kiểm định trước khi tin kết quả | Theo phần đo của P2 và báo cáo nhóm, công sửa là 6,5 so với 12 nếu vẽ từ đầu, tiết kiệm khoảng 46% | Dùng kết quả này làm mốc tham khảo; tôi không trực tiếp thực hiện phần đo T1 |
| Vòng 1 · Đọc báo cáo lo6 | Lo6 có dấu hiệu L-Z rõ ở Car và Cyclist; cần chọn đúng phạm vi và tham số sửa | Báo cáo gốc của nhóm ghi đáy − mặt đất Car +0,526 m trên 73 box gần, Cyclist +0,844 m trên 38 box; các lô khác lần lượt +0,100 và +0,116 m | Đối chiếu mặt đất cục bộ, xác nhận trên mẫu box rồi mới sửa; Pedestrian chỉ có 5 box nên chưa đủ cơ sở kết luận riêng |
| Vòng 2 · Phần được phân công lo5 | Không nên sửa toàn lô bằng một phép dịch khi vấn đề là box ma; cần phân biệt lỗi lẻ với lỗi lặp | Hồ sơ cuối của nhóm ghi QC lo5 có 5/8 box E6 nặng, trong khi 5 lô còn lại không có E6 trong 52 box QC; nhóm chọn Rework. Đây là số liệu tổng hợp sau QC, không phải quan sát của riêng tôi tại thời điểm vòng 2 | Ghi đúng frame/box và nguồn quan sát; không tự nhận đã mở box lo5 vì nhật ký hiện chưa có dòng mang mã P5 |
| Vòng 3 · Phần được phân công lo4 | Phép tăng kích thước Car cải thiện chỉ số, nhưng vẫn cần xác minh trên box khác trước khi chấp nhận | Theo báo cáo nhóm, sau scale ×1,16 và giữ đáy, trung vị Car từ 3,54 × 1,49 × 1,27 lên 4,11 × 1,72 × 1,48 m; tỉ lệ trong Bảng 4.3 từ 0% lên 53%. Nhật ký P3 còn ghi 4/5 box sau sửa hơi nhỏ | Đối chiếu kích thước với đám điểm và kiểm tra đáy có bị đổi không. Hồ sơ chưa ghi lượt xác minh lo4 mang mã P5, nên tôi chưa nhận đã hoàn tất phần quan sát này |
| Một cảnh báo cần thận trọng khi bác bỏ | Tôi chưa có đủ bằng chứng để gọi L-Z Cyclist lo6 là cảnh báo nhầm | Starter từng trả L-NONE, nhưng script hoàn thiện đo đáy − mặt đất Cyclist −0,252 m trên 9 box; QC lo6 ghi 8/8 OK nhưng chỉ có 2 Cyclist | Xem đúng các Cyclist bị cảnh báo, ghi kết quả thay vì suy rằng QC không thấy lỗi nghĩa là mọi box đều đúng |
| Một trường hợp phải sửa thêm | Hai Bus lo6 cần được cập nhật tiếp trước khi xuất bản cuối | So hai bản xuất, đáy Bus s03f57 p11 đổi từ +0,106 xuống −1,921 m; Bus s05f41 p10 từ +0,901 xuống −1,786 m | Kiểm tra hình học với vật thật; mẫu QC 8 box lo6 không có Bus. Hồ sơ không chứng minh tôi từng định giữ nguyên hai box này |

Bài học của tôi là phải tách ba việc: phát hiện dấu hiệu bằng script, xác nhận bằng quan sát và quyết định dựa trên bản cuối. Một phép sửa có thể cải thiện Car nhưng làm Cyclist bị hạ quá tay; vì vậy không nên áp dụng tham số chỉ để đưa trung vị về mốc tham chiếu. Khi làm việc theo vòng, tôi cần ghi ngay người kiểm, frame, box và kết quả để việc bàn giao có thể đối chiếu được.

Trong thực tế, tôi còn trực tiếp sửa lo6 ngoài bảng luân phiên. Phần việc này đã được mô tả ở mục 2; nó không thay thế bằng chứng thực hiện lo5 ở vòng 2 hay lo4 ở vòng 3. Nhật ký chưa đầy đủ là hạn chế cần ghi nhận, không thể khắc phục chỉ bằng cách viết lại báo cáo.

Theo [báo cáo nhóm](group_report.md), nhóm chưa thuyết trình/phản biện T8 và chưa nhận đáp án lỗi thật. Nhận xét trên là tự đánh giá từ hồ sơ hiện có, chưa phải kết luận sau đối chiếu đáp án của coach.

## 5. Sử dụng AI

Tôi dùng ChatGPT/Codex hỗ trợ đọc hướng dẫn, giải thích chỉ số, soạn lệnh/script cập nhật Z, .. Script ban đầu gặp lỗi so sánh `ShapeType` của CVAT SDK với chuỗi; đã sửa và kiểm tra nhận diện cuboid trước khi chạy lại.


## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào? Nêu một mã L-* và số đo có thể xác minh.**

Lỗi cả lô là cùng một kiểu sai lặp có tính hệ thống trên nhiều box của cùng class. Lỗi một box có thể là sai lớp, box ma hoặc lệch vị trí riêng lẻ. Ví dụ `L-Z` lo6: Car có trung vị đáy − mặt đất +0,526 m trên 73 box gần, so với +0,100 m ở các lô khác; Cyclist +0,844 m trên 38 box, so với +0,116 m. Người khác có thể đối chiếu `batch_rule_base` trong `batch_report.json`, quy tắc đo và mẫu box, thay vì suy từ một trường hợp bất thường.

**2. Sau phép sửa, bằng chứng nào quyết định giữ hay hoàn tác?**

Tôi giữ phép sửa khi độ lệch về gần mặt đất và các lô đối chiếu, đồng thời ít nhất hai box khác với box điều tra được xác minh đúng. Nếu box chìm, lệch hơn hoặc số đo đổi chiều quá mức thì cần điều chỉnh/hoàn tác. Car lo6 từ +0,526 m xuống +0,052 m là tín hiệu cải thiện. Cyclist từ +0,844 m xuống −0,252 m là dấu hiệu cần kiểm lại. QC ghi 8/8 OK chưa thay thế xác minh trực tiếp nhóm Cyclist bị cảnh báo, nhất là khi nhật ký thiếu hai box vòng 3. Tập box trước/sau cũng đã đổi, nên hai trung vị không đủ chứng minh toàn bộ thay đổi do một phép dịch.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC thì làm gì?**

Xem hết 7 box và chọn **Hold**, giữ Hold đến lúc nộp theo hướng dẫn lab. Ghi số box và lý do vào `qc_shortfall` của lô trong `ket-qua/diagnosis.json`, điền `root_cause` hợp lệ theo bằng chứng, đồng thời ghi số thực tế và seed trong `ket-qua/decision.md`. Bù mẫu từ lô khác để đạt ít nhất 60 box toàn nhóm nếu còn đủ dữ liệu.
