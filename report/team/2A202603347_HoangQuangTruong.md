# Báo cáo cá nhân · Day 23

- MSSV **2A202603347**
- Họ và tên **Hoàng Quang Trường**
- Nhóm **Nhom999 · L2 ca chiều**
- Phần phụ trách **OMS · Bài 2 và Bài 4**

## Phần việc và bằng chứng

- [Mã OMS](../../src/qc_oms.py) thực hiện TODO-6 và TODO-7. Phần dây kiểm mặt nạ chéo theo ghế, cổ tay Visible nằm trong mặt nạ và phần giao trên 30% mặt nạ nhỏ. Phần pose kiểm thiếu skeleton, Occluded đồng thời với Outside, scope khi dưới 6 điểm Visible còn mốc đầu và thứ tự trái/phải của vai, hông. Phần nâng cao lấy vùng ghế của lô và kiểm ghế theo trung điểm hông, căn cứ nhãn dây và ghế trẻ em.
- Tự kiểm CAB-L01 bằng `src/cham_report.py`. OMS bắt buộc từ 3/7 lỗi (recall 42,9%) lên **7/7 (recall 100%, precision 77,8%)**. Hai cờ `thieu_mat_na` ngoài đáp án được tính là cờ nhầm. OMS nâng cao bắt 3/3 lỗi, precision 50% vì có thêm cờ ghế trống hoặc ghế theo hông cần xem ảnh. Toàn script tại nhánh này đạt precision 87,0%, recall 76,9% (20/26), khi TODO DMS chưa được tích hợp.
- [Danh sách issue](../../ket-qua/issue_list.csv) ghi 22 cờ OMS CAB-B01, I-O01 đến I-O22, kèm ảnh, điều khoản, kết luận và cách xử lý. [Prompt và thử nghiệm](../../ket-qua/prompt_ai.md) ghi kết quả 5/5 ca sai và 0/5 ca đúng bị cờ nhầm cho `pose_occ_out`.

## Kiểm chéo DMS trên bản fork có sẵn

| Mẫu | Đối chiếu | Kết luận |
| --- | --- | --- |
| `cab_1002`, frame 195 | [Ảnh](../../ket-qua/issue/cross_dms_cab_1002_f195.png) thấy điện thoại và nhãn gaze=phone. Dòng 4 của events ghi start 269, end 120. Frames 120–269 đều có gaze=phone. | Xác nhận cờ `end_nho_hon_start`. Soát hai biên rồi sửa thứ tự start/end. |
| `cab_1005`, frame 144 | [Ảnh](../../ket-qua/issue/cross_dms_cab_1005_f144.png) thấy mắt nhắm. Dòng 8 ghi eyes_closed 141–146, chỉ 6 frame, gồm 3 frame closed, 2 half và 1 open. | Xác nhận cờ `su_kien_qua_ngan`. Giữ nhãn từng frame, xem lại việc gán sự kiện với yêu cầu tối thiểu 16 frame. |
| `cab_1007`, frame 170 | [Ảnh](../../ket-qua/issue/cross_dms_cab_1007_f170.png) thấy mắt nhắm. Hai dòng 9 và 10 ghi eyes_closed 150–185 và 156–194, giao 156–185. | Mẫu kiểm độc lập cho TODO-3. Bình đối chiếu ranh giới và xử lý đoạn chồng. |

Đã kiểm hai cờ DMS từ checker sẵn có và một đoạn chồng tìm trong bảng gốc. Tại thời điểm kiểm, fork chưa có nhánh hay danh sách cờ của Bình để đối chiếu.

## Phần OMS bàn giao cho Ô 4

Máy quét 40 ảnh và 264 annotation COCO của CAB-B01. Phần OMS sinh 22 cờ, gồm 8 mức cao, 9 mức trung bình và 5 mức thấp. Đã mở ảnh cho toàn bộ 22 cờ trên 18 ảnh, đồng thời đọc CSV cho các quyết định về pose. Có 18 cờ chỉ tới lỗi thật và 4 cờ hợp lệ, tỷ lệ xác nhận theo cờ **81,8%**. Một lỗi gốc có thể xuất hiện ở hai quy tắc. Kiểm thêm 4 ảnh không có cờ (1, 5, 14, 30) với các tình huống dây, ghế trẻ em và vật nhỏ, chưa thấy lỗi trong các hạng mục kiểm của mẫu này.

Đề nghị **Rework phần OMS** trước khi xét phát hành lô. Ưu tiên tài xế gán nhầm tuổi (I-O02), thiếu mặt nạ chéo thực sự (I-O04), cờ pose xung đột hoặc thiếu skeleton (I-O08, I-O10) và trẻ còn thiếu nhãn person (I-O19). Bàn giao số liệu này theo phiên bản OMS hiện tại. Số cờ và issue cần đối chiếu lại với report chung sau khi Long gộp mã DMS và chốt script.

## Điều rút ra

Ở ảnh 33, cờ thiếu mặt nạ chéo xuất hiện vì `belt=fastened` nhưng ngực bị che. Sửa `belt=unknown` và chỉ gán vùng dây quan sát được. Ở ảnh 38, mặt nạ đã có ở S3 và hông cũng chỉ về S3, nên sửa seat đang gán S4. Quy tắc ghế trẻ em trống chỉ kiểm quan hệ giữa các box. Cần mở ảnh để phân biệt bốn ghế trống thật với trường hợp thiếu box trẻ ở ảnh 36. Trẻ có `can_review=true` là hợp lệ, như ca đối chứng ảnh 14.

Script còn có thể bỏ lọt box lỏng, dây bị cắt sai ở vị trí ngoài hai cổ tay và người thiếu toàn bộ annotation ngoài ghế trẻ em. Khi duyệt lô lớn hơn, bổ sung mẫu ảnh không cờ theo điều kiện che khuất và rà phần dây nhìn được.
