# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Nguyễn Nhân Thành Long (tổng hợp; bản nháp: Cao Quý Bình) · Ngày: 09/12/2026 · Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

## 1. Máy quét gì

Report `ket-qua/report_CAB-B01.csv` do `python src/kiem_cabin.py lo/CAB-B01` sinh ra ở commit nộp.

| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---:|---:|---:|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest, 56 phiếu, 354 dòng chia tập, 15 ô ma trận | 30 | 27 |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2.880 frame | 16 | 12 |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 annotation | 20 | 6 |
| **Tổng** | — | **66** | **45** |

Còn 16 cờ mức trung bình và 5 cờ mức thấp. Trên lô luyện CAB-L01, phiên bản này đạt precision 96,3% và recall 100% (26/26) phần bắt buộc theo `src/cham_report.py`.

## 2. Người xem gì

- **Cách chọn mẫu:** mở toàn bộ 6 cờ OMS mức cao. Với mỗi loại quy tắc còn lại, mở ít nhất một cờ đại diện. Tổng cộng có 42 issue trong `ket-qua/issue_list.csv`: 15 hồ sơ, 7 DMS, 20 OMS.
- **Hồ sơ (Long):** đối chiếu 30 cờ, gom thành 15 issue I-H01–I-H15, với manifest, phiếu đồng ý, chia tập và mục tiêu ma trận. Ma trận phủ được đếm lại độc lập bằng script riêng. Kết quả: 14 lỗi thật, 1 hợp lệ (I-H12, "GPS tắt" không có toạ độ).
- **DMS (Bình):** 7 issue I-D01–I-D07 có ảnh frame hoặc biểu đồ EAR. Riêng cab_1003 đã mở clip tại các frame 154, 160, 165, 171. Kết quả: cả 7 là lỗi thật. I-D07 là lỗi landmark do lóa kính, không phải lỗi nhãn eye.
- **OMS (Trường):** mở ảnh cho toàn bộ 20 cờ trên 18 ảnh, đọc CSV cho các quyết định về pose. Kết quả: 16 lỗi thật, 4 hợp lệ (ghế trẻ em trống thật: I-O14, I-O17, I-O20, I-O22).
- **Tổng các mục đã xem:** 37 lỗi thật, 5 hợp lệ, precision ước lượng ≈ 88%. Mẫu chọn theo cờ nên không đại diện cho toàn lô.
- **Mẫu ngoài cờ:**
  - Hồ sơ: đọc toàn bộ 8 dòng manifest có ghi_chu và mọi tên file khác mẫu `cab_*/syn_*`. Thấy 3 lỗi danh tính mà checker cơ bản bỏ lọt (tên viết thường, toạ độ không có chữ GPS, biển số). Nhóm đã viết quy tắc nâng cao bắt lại cả 3 (I-H13–I-H15). Lô luyện không phát sinh cờ nhầm mới.
  - OMS: xem 4 ảnh không có cờ (1, 5, 14, 30), chưa thấy lỗi trong các hạng mục kiểm.
  - DMS: chưa lấy mẫu clip ngoài cờ.
  - Chưa đủ cơ sở định lượng tỷ lệ lỗi lọt.

## 3. Rủi ro đã biết

- **Script không thấy được:**
  - Landmark sai vị trí nhưng vẫn đủ schema.
  - Sự kiện lệch ranh giới nhưng vẫn phủ quá nửa đoạn nhãn.
  - Box OMS lỏng, dây bị cắt sai ở vị trí ngoài hai cổ tay.
  - Người thiếu toàn bộ annotation ngoài ghế trẻ em.
  - Danh tính ở dạng khác các mẫu đã mã hoá (ví dụ tên không dấu không bắt đầu bằng họ phổ biến).
- **Quy tắc còn báo nhầm:**
  - Checker danh tính cơ bản bắt chữ "GPS" kể cả khi không có toạ độ (I-H12). Nhóm giữ nguyên checker có sẵn, còn quy tắc nâng cao chỉ cờ khi có toạ độ.
  - `ghe_tre_khong_tre` (mức thấp) tạo ứng viên ghế trẻ em trống: 4/5 là ghế trống thật, phải mở ảnh mới quyết được.
  - Cờ EAR cần mở video để tách lỗi nhãn eye với lỗi landmark.
- DMS chưa có mẫu ngoài cờ. Đợt sau cần lấy ngẫu nhiên vài đoạn mỗi clip.

## 4. Quyết định lô: Release / Hold / Rework

- **Quyết định: HOLD**, kèm Rework phần nhãn DMS/OMS.
- **Lý do (dẫn mã issue):**
  - Có dữ liệu chưa được phép sử dụng:
    - Clip thật thiếu phiếu: I-H01, I-H02.
    - Người đã rút đồng ý: I-H03.
    - Phiếu thiếu mục hoặc do nhân viên tick hộ: I-H04, I-H05.
    - Phiếu sai người: I-H06.
  - Lộ danh tính:
    - Tên thật trong tên file: I-H10, I-H13.
    - Toạ độ vị trí: I-H11, I-H14.
    - Biển số xe: I-H15.

  Các mục này chặn việc gửi lô bất kể chất lượng nhãn. Ngoài ra:
  - Chia tập sai: synthetic trong test (I-H07), P002 rò rỉ giữa train/test (I-H08).
  - Ma trận thiếu clip khẩu trang ở 3 ô (I-H09).
  - Nhãn DMS cần sửa: I-D01–I-D06, cùng landmark ở I-D07.
  - Nhãn OMS cần sửa: I-O01–I-O10, I-O13, I-O15, I-O16, I-O18, I-O19, I-O21.
- **Việc phải xong trước khi gửi khách:**
  1. Xoá clip và nhãn của P021 (đã rút), ghi log, báo team model.
  2. Tạm giữ clip của P026, P035, P039, P045 và cab_2094 cho tới khi có phiếu hợp lệ.
  3. Đổi tên file chứa họ tên, xoá toạ độ và biển số khỏi ghi_chu.
  4. Chuyển synthetic về train, đưa toàn bộ clip của P002 về một tập.
  5. Thu thêm clip khẩu trang: nắng gắt +10, đêm IR +3, hầm +2.
  6. Sửa nhãn DMS/OMS theo bằng chứng từng frame/ảnh, không sửa hàng loạt theo cờ.
  7. Chạy lại script, lấy mẫu cả mục bị cờ lẫn không bị cờ (gồm DMS), rồi mới xét Release.
