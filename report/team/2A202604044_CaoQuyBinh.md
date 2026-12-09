# Báo cáo cá nhân · Day 23

- MSSV: 2A202604044
- Họ và tên: Cao Quý Bình
- Tên nhóm: Nhom999

## Phần việc và bằng chứng

Phụ trách DMS: triển khai TODO-3, TODO-4 và TODO-5 trong src/qc_dms.py, nối các hàm vào src/kiem_cabin.py, sửa các cờ phụ cho event đảo/quá ngắn và gộp giá trị gaze không hợp lệ theo đoạn. Checker đối chiếu event với nhãn từng frame, tính EAR theo từng clip, và rà ID trùng trong group, skeleton thiếu, Occluded + Outside và trái/phải theo ảnh.

Sau khi tích hợp OMS và hồ sơ trên nhánh main, lô luyện đạt precision 96,3%, recall 100% cho phần bắt buộc. Lô CAB-B01 hiện có 16 cờ DMS; issue DMS I-D01–I-D07 có bằng chứng ảnh/video trong ket-qua/issue/ và chi tiết tại ket-qua/issue_list.csv.

## Điều rút ra

EAR thấp không tự chứng minh nhãn eye sai. Ở I-D07, tôi mở cab_1003 tại frame 154, 160, 165 và 171. Người tham gia đeo kính; phản quang che mắt trái làm landmark 14–21 co cụm và EAR giảm, trong khi mắt phải mở. Kết luận là sửa landmark mắt trái và giữ nhãn eye=open. Các cờ event cũng phải đối chiếu video; cờ sự kiện đảo đã được chuẩn hóa khoảng khi so nhãn frame để tránh báo thiếu event giả.