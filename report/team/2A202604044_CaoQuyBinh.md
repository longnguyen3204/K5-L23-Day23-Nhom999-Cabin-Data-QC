# Báo cáo cá nhân · Day 23

- MSSV: 2A202604044
- Họ và tên: Cao Quý Bình
- Tên nhóm: Nhom999

## Phần việc và bằng chứng

Phụ trách DMS: triển khai TODO-3, TODO-4 và TODO-5 trong src/qc_dms.py, đồng thời nối các hàm vào src/kiem_cabin.py. Checker đối chiếu event với nhãn từng frame, kiểm tra giá trị nhãn, tính EAR theo từng clip, và rà cấu trúc Facial Landmark 50 gồm ID trùng trong group, skeleton thiếu, Occluded + Outside và trái/phải theo ảnh.

Trên lô CAB-L01, report đạt precision 88,0% và recall 84,6% cho toàn script sau khi tích hợp các phần của nhóm. Trên CAB-B01, checker phát hiện 22 cờ DMS trong tổng 52 cờ. Tôi đã chọn và mở 7 ảnh DMS đại diện, ghi bằng chứng và hướng xử lý tại ket-qua/issue_list.csv (I-D01–I-D07), ảnh lưu trong ket-qua/issue/. Các cờ gồm event thiếu/đảo khoảng/quá ngắn, nhãn gaze không hợp lệ, EAR lệch nhãn và thiếu skeleton.

## Điều rút ra

EAR thấp chỉ là dấu hiệu cần rà soát. Với I-D07, biểu đồ cho thấy EAR mắt trái thấp khi nhãn frame là open, nhưng cần xem video từng frame để phân biệt nhãn mắt sai với landmark sai. Tương tự, cờ thiếu event cần so khoảng event với frame thật; không nên sửa hàng loạt chỉ dựa trên cờ của script.
