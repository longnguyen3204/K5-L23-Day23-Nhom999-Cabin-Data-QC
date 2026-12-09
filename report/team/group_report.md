# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Nguyễn Nhân Thành Long (tổng hợp; bản nháp: Cao Quý Bình) · Ngày: 09/12/2026 · Guideline: Day21-DMS và Day22-OMS

## 1. Máy quét gì

| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---:|---:|---:|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest cùng bảng liên quan | 27 | 24 |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2.880 frame | 16 | 12 |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 annotation | 20 | 6 |
| **Tổng** | — | **63** | **42** |

Còn 16 cờ mức trung bình và 5 cờ mức thấp. Report được tạo lại sau khi gộp main và sửa checker. Tổng hiện tại là 63; con số 69 trước đó tính 5 frame gaze lỗi thành 5 cờ và còn hai cờ phụ phát sinh từ event đảo/quá ngắn. Bản hiện tại gộp gaze lỗi thành đoạn 300–304 và không phát sinh hai cờ phụ đó.

## 2. Người xem gì

- Đã rà 7 issue DMS I-D01–I-D07 bằng ảnh/biểu đồ và mở clip cab_1003 tại frame 154, 160, 165, 171. Đã đối chiếu 20 issue OMS I-O01–I-O10 và I-O13–I-O22 theo ảnh của phụ trách OMS. 12 nhóm issue hồ sơ I-H01–I-H12 được đối chiếu với bảng nguồn.
- Trong 27 issue DMS/OMS có ảnh, 23 mục được xác định là lỗi thật và 4 mục là hợp lệ; precision của mẫu ảnh này là 85,2%. Đây là mẫu chọn theo cờ, không đại diện toàn lô. Chưa lấy mẫu ngẫu nhiên các mục không bị cờ nên chưa ước lượng recall/lỗi lọt.
- Kết luận I-D07: cab_1003 thuộc người đeo kính. Mắt phải nhìn thấy mở; phản quang che mắt trái, các landmark 14–21 co cụm lên vùng lóe sáng trong các frame đã mở, khiến EAR thấp. Giữ nhãn eye=open và sửa landmark mắt trái; không sửa nhãn eye thành closed.

Ảnh DMS/OMS và tham chiếu frame nằm trong ket-qua/issue/. Issue hồ sơ trỏ tới bảng, khóa/dòng và cột cần kiểm tra trong ket-qua/issue_list.csv.

## 3. Rủi ro đã biết

- Checker chỉ rà quy tắc cấu trúc và quan hệ nhãn đã mã hóa. Landmark sai vị trí nhưng vẫn đủ schema, event lệch ranh giới nhưng còn phủ một phần, hoặc box OMS lỏng có thể lọt.
- Các cờ EAR vẫn cần mở video để tách lỗi eye label khỏi landmark. Quy tắc tùy chọn ghe_tre_khong_tre tạo các ứng viên ghế trẻ em trống; bốn trường hợp đã được đánh dấu hợp lệ trong issue-list, cần giữ quyết định theo ảnh.
- Checker danh tính cơ bản vẫn bắt nhầm ghi chú “GPS tắt” không có tọa độ tại I-H12; giữ nguyên ghi chú.

## 4. Quyết định lô: Release / Hold / Rework

- **Quyết định: HOLD.**
- Lý do: các vấn đề phiếu/đồng ý và quyền riêng tư tại I-H01–I-H06, I-H10–I-H11; rò rỉ người và synthetic trong test tại I-H07–I-H08; thiếu phủ ma trận tại I-H09. Cần sửa các lỗi DMS I-D01–I-D06, xử lý landmark I-D07 và khắc phục các lỗi OMS đã xác nhận trong I-O01–I-O10, I-O13, I-O15–I-O16, I-O18–I-O19, I-O21.
- Trước khi chuyển tiếp, giữ dữ liệu thiếu/sai phiếu và dữ liệu đã rút khỏi mọi luồng sử dụng; khắc phục thông tin nhận dạng, chia tập, ô ma trận và nhãn DMS/OMS theo từng bằng chứng. Sau đó chạy lại report và lấy mẫu cả mục bị cờ lẫn không bị cờ rồi mới cân nhắc Release.