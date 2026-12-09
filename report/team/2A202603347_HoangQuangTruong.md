# Báo cáo cá nhân · Day 23

- MSSV **2A202603347**
- Họ và tên **Hoàng Quang Trường**
- Nhóm **Nhom999 · L2 ca chiều**
- Phần phụ trách **OMS · Bài 2 và Bài 4**

## Phần việc và bằng chứng

- [Mã OMS](../../src/qc_oms.py) thực hiện TODO-6 và TODO-7. Phần dây kiểm mặt nạ chéo theo ghế, cổ tay Visible nằm trong mặt nạ và phần giao trên 30% mặt nạ nhỏ. Phần pose kiểm thiếu skeleton, Occluded đồng thời với Outside, scope khi dưới 6 điểm Visible còn mốc đầu và thứ tự trái/phải của vai, hông. Phần nâng cao lấy vùng ghế của lô và kiểm ghế theo trung điểm hông, căn cứ nhãn dây và ghế trẻ em.
- Tự kiểm CAB-L01 bằng `src/cham_report.py`. OMS bắt buộc bắt đủ **7/7 lỗi (recall 100%, precision 100%)**. Sau khi tách ca che vai và ca lệch ghế sang mã tương ứng, chỉ còn cờ thiếu mặt nạ thật ở ảnh 8, ann=43. OMS nâng cao bắt 3/3 lỗi, precision 50% vì các cờ ghế trống và ghế lệch vẫn cần nhìn ảnh. Bản tích hợp thử với nhánh `binh` đạt **recall 100% (26/26), precision 89,7%** cho toàn bộ nhóm quy tắc bắt buộc.
- [Danh sách issue](../../ket-qua/issue_list.csv) ghi 20 cờ OMS CAB-B01. Giữ mã issue đã dùng để tiện đối chiếu, bỏ I-O11 và I-O12 vì hai lỗi gốc đã có ở I-O18 và I-O21. [Prompt và thử nghiệm](../../ket-qua/prompt_ai.md) ghi kết quả 5/5 ca sai và 0/5 ca đúng bị cờ nhầm cho `pose_occ_out`.

## Kiểm chéo DMS của Bình

Chạy checker tại commit `1fff2da` trên CAB-B01 rồi mở đủ 7 ảnh và biểu đồ bằng chứng của nhánh `binh`. Đối chiếu mã cờ với `frames.csv`, `events.csv` và `face_points.csv`.

| Mẫu | Đối chiếu và đề xuất |
| --- | --- |
| `cab_1001` [frame 260](https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC/blob/1fff2da607b86b2270311a202953aa333e3954e0/ket-qua/issue/xem_cab_1001_f260.png) | `frame_thieu_su_kien` 226–288 đi cùng `su_kien_vs_frame` 286–348. Đoạn thật có 63/63 frame `mouth=yawn`, dòng 3 đang lệch và chỉ khớp 3/63 frame. Sửa khoảng sự kiện về 226–288 sau khi kiểm biên. |
| `cab_1002` [frame 150](https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC/blob/1fff2da607b86b2270311a202953aa333e3954e0/ket-qua/issue/xem_cab_1002_f150.png) | Dòng 4 đảo start=269 và end=120. Cả 150 frame trong 120–269 có `gaze=phone` và ảnh thấy điện thoại. Hai cờ `end_nho_hon_start` và `frame_thieu_su_kien` cùng chỉ tới dòng này. Sửa thứ tự mốc trước khi xét thêm sự kiện. |
| `cab_1003` [biểu đồ EAR](https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC/blob/1fff2da607b86b2270311a202953aa333e3954e0/ket-qua/issue/xem_cab_1003_ear.png) | Xác nhận `ear_vs_nhan` mắt trái 154–171. Khung 160 thấy mắt vẫn mở và kính lóa, điểm mí trái tụ lại. Giữ nhãn `eye=open` ở frame đã xem và rà điểm mí trên đoạn. |
| `cab_1003` [frame 240](https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC/blob/1fff2da607b86b2270311a202953aa333e3954e0/ket-qua/issue/xem_cab_1003_f240.png) | Xác nhận `frame_thieu_su_kien` cho 230–277. Cả 48 frame đều `eye=closed`, dòng 5 chỉ bao 60–104. Kiểm biên trước khi thêm sự kiện thứ hai. |
| `cab_1004` [frame 302](https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC/blob/1fff2da607b86b2270311a202953aa333e3954e0/ket-qua/issue/xem_cab_1004_f302.png) | Xác nhận `gia_tri_khong_hop_le`. `gaze` để trống ở cả 5 frame 300–304. Rà ảnh và điền giá trị hợp lệ cho từng frame. |
| `cab_1005` [frame 143](https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC/blob/1fff2da607b86b2270311a202953aa333e3954e0/ket-qua/issue/xem_cab_1005_f143.png) | Xác nhận `su_kien_qua_ngan` ở 141–146. Đoạn dài 6 frame, chỉ 3 frame `closed`, dưới ngưỡng 16. Giữ nhãn từng frame và rà lại việc gán sự kiện. |
| `cab_1006` [frame 25](https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC/blob/1fff2da607b86b2270311a202953aa333e3954e0/ket-qua/issue/xem_cab_1006_f25.png) | Xác nhận `thieu_skeleton` ở 20–80. Frame 25 thấy thiếu toàn bộ điểm 5–9 của `longmayphai`. Gán lại nhóm điểm theo quy ước Visible, Occluded và Outside. |

Mẫu bổ sung [`cab_1007`, frame 170](../../ket-qua/issue/cross_dms_cab_1007_f170.png) xác nhận `chong_lan` với hai dòng `eyes_closed` 150–185 và 156–194, giao 156–185. Các kết quả kiểm chéo ở đây là đối chiếu ảnh và report do nhánh Bình sinh ra. Nhánh này chưa có các dòng DMS trong `issue_list.csv`.

## Phần OMS bàn giao cho Ô 4

Máy quét 40 ảnh và 264 annotation COCO của CAB-B01. Phần OMS sinh 20 cờ, gồm 6 mức cao, 9 mức trung bình và 5 mức thấp. Đã mở ảnh cho đủ 20 cờ trên 18 ảnh, đồng thời đọc CSV cho các quyết định về pose. Có 16 cờ chỉ tới lỗi thật và 4 cờ hợp lệ, tỷ lệ xác nhận theo cờ **80,0%**. Một lỗi gốc có thể xuất hiện ở hai quy tắc. Kiểm thêm 4 ảnh không có cờ (1, 5, 14, 30) với các tình huống dây, ghế trẻ em và vật nhỏ, chưa thấy lỗi trong các hạng mục kiểm của mẫu này.

Đề nghị **Rework phần OMS** trước khi xét phát hành lô. Ưu tiên tài xế gán nhầm tuổi (I-O02), thiếu mặt nạ chéo thực sự (I-O04), cờ pose xung đột hoặc thiếu skeleton (I-O08, I-O10) và trẻ còn thiếu nhãn person (I-O19). Bàn giao số liệu này theo phiên bản OMS hiện tại. Số cờ và issue cần đối chiếu lại với report chung sau khi Long gộp mã DMS và chốt script.

## Điều rút ra

Ở ảnh 33, `belt_khong_can_cu` (I-O18) chỉ ra `belt=fastened` khi ngực và hai vai bị che. Sửa `belt=unknown` và chỉ gán vùng dây quan sát được. Ở ảnh 38, mặt nạ đã có ở S3 và hông cũng chỉ về S3. Sửa seat đang gán S4 theo `seat_theo_hong` (I-O21). Quy tắc ghế trẻ em trống chỉ kiểm quan hệ giữa các box. Cần mở ảnh để phân biệt bốn ghế trống thật với trường hợp thiếu box trẻ ở ảnh 36. Trẻ có `can_review=true` là hợp lệ, như ca đối chứng ảnh 14.

Script còn có thể bỏ lọt box lỏng, dây bị cắt sai ở vị trí ngoài hai cổ tay và người thiếu toàn bộ annotation ngoài ghế trẻ em. Khi duyệt lô lớn hơn, bổ sung mẫu ảnh không cờ theo điều kiện che khuất và rà phần dây nhìn được.
