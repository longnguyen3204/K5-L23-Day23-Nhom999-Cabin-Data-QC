# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Cao Quý Bình (2A202604044) · Ngày: 09/12/2026 · Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

## 1. Máy quét gì

| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---:|---:|---:|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest cùng bảng phiếu/chia tập/ma trận | 27 | 24 |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2.880 frame | 22 | 18 |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 annotation | 3 | 3 |
| **Tổng** | — | **52** | **45** |

Các cờ còn lại ở mức trung bình: 7. DMS gồm sự kiện đảo khoảng, sự kiện quá ngắn, sự kiện lệch/thiếu so với nhãn frame, giá trị nhãn ngoài schema, EAR lệch nhãn, trùng ID điểm, thiếu skeleton, Occluded + Outside, đảo trái/phải và hai event cùng loại chồng lấn.

## 2. Người xem gì

- Đã mở 10 ảnh minh chứng: 7 cờ DMS (I-D01–I-D07) và cả 3 cờ OMS mức cao (I-O01–I-O03). Đã đối chiếu các cờ hồ sơ I-H01–I-H12 với manifest, phiếu đồng ý, chia tập và mục tiêu ma trận.
- Trong 10 ảnh DMS/OMS đã xem, 10 mục có dấu hiệu lỗi thật; các lỗi cấu trúc DMS và thuộc tính OMS được xác nhận trực tiếp từ bảng nguồn. I-D07 cần mở video để quyết định nhãn mắt hay landmark sai; ảnh biểu đồ chỉ xác nhận EAR thấp so với baseline clip.
- Mẫu mở ảnh được chọn theo các nhóm lỗi khác nhau, không phải mẫu ngẫu nhiên. Chưa kiểm tra mẫu không bị gắn cờ nên chưa ước lượng được tỷ lệ lỗi bỏ lọt hay precision đại diện cho toàn lô.

Ảnh DMS và OMS được lưu trong ket-qua/issue/; mỗi dòng I-D01–I-D07 và I-O01–I-O03 trỏ tới ảnh tương ứng. Với các cờ hồ sơ, bằng chứng là tên bảng, dòng/khóa và cột liên quan trong issue_list.csv.

## 3. Rủi ro đã biết

- Script chỉ kiểm tra quy tắc cấu trúc và quan hệ nhãn đã mã hóa; không thay thế việc xem toàn bộ clip/ảnh. Các trường hợp vị trí landmark sai nhưng vẫn đủ schema, event đặt sai ranh giới nhưng vẫn phủ một phần, và box/nhãn OMS không hợp lý về hình học có thể bị bỏ lọt.
- EAR là cờ rà soát: EAR thấp có thể do nhãn eye sai hoặc landmark sai. Cần mở clip theo từng frame trước khi sửa. Bộ checker danh tính cơ bản cũng bắt nhầm ghi chú “GPS tắt” ở I-H12; giữ nguyên ghi chú vì không chứa tọa độ.
- Chưa lấy mẫu ngẫu nhiên các dòng không bị gắn cờ; chưa có cơ sở định lượng recall trên lô CAB-B01.

## 4. Quyết định lô: Release / Hold / Rework

- **Quyết định: HOLD.**
- Lý do: các vấn đề hồ sơ/đồng ý và quyền riêng tư cần xử lý trước khi sử dụng; xem I-H01–I-H06, I-H10–I-H11. Còn rò rỉ người giữa train/test và synthetic trong test tại I-H07–I-H08; ma trận thiếu phủ tại I-H09. DMS/OMS cần xử lý các mục lỗi thật I-D01–I-D06 và I-O01–I-O03; xác minh EAR theo video ở I-D07.
- Việc phải xong trước khi chuyển tiếp: giữ các clip thiếu/sai phiếu và dữ liệu của người đã rút khỏi mọi luồng sử dụng; khắc phục tên/tọa độ nhận dạng, chia tập và ô ma trận; sửa nhãn DMS/OMS theo bằng chứng từng frame/ảnh; sau đó chạy lại checker, lấy mẫu cả dòng bị cờ và không bị cờ, rồi mới cân nhắc Release.
