# Nhờ trợ lý AI viết quy tắc pose_occ_out · Day 23

## Prompt đã dùng

1. **Dữ liệu vào**. Dùng `oms/pose_points.csv` với khóa `person_ann_id` và `point` (1–17). Hai cột `occluded` và `outside` là chuỗi `"0"` hoặc `"1"`. Các cột `x`, `y` tính bằng pixel. Nối `person_ann_id` với ID annotation lớp `person` trong `oms/instances_default.json` để lấy `image_id`. Hàm nhận các bảng đã nạp.
2. **Quy tắc**. Bài 4 quy định một điểm không thể vừa Occluded vừa Outside. Chỉ gắn cờ khi cả hai bằng `"1"`, kể cả khi tọa độ trống. Gộp các số điểm vi phạm của cùng annotation thành một cờ.
3. **Kết quả ra**. Gọi hàm ghi cờ theo các cột `phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet` với `oms`, `image_id`, `ann=<person_ann_id>`, `pose_occ_out`, `cao`, `Bài 4` và danh sách điểm vi phạm.
4. **Ràng buộc**. Phần kiểm này chỉ dùng Python chuẩn, dưới 15 dòng, không đọc ảnh hay video. Dùng dòng giả lập để thử biên. Không suy đoán trạng thái thực tế của điểm từ cờ.

## Thử trên mã đã tích hợp

Gọi trực tiếp `qc_oms.todo7_bai4_pose` và đếm đúng mã `pose_occ_out`. Mỗi ca có một annotation riêng, scope mẫu là `UNCERTAIN_SCOPE`. Bộ thử cũng đối chiếu chính xác `image_id`, vị trí annotation, cấp độ và bài của từng cờ.

| Ca | Điểm và cặp (occluded, outside) | Cờ kỳ vọng | Cờ thực tế |
| --- | --- | ---: | ---: |
| S1 | 1=(1,1) | 1 | 1 |
| S2 | 14=(1,1) | 1 | 1 |
| S3 | 17=(1,1) | 1 | 1 |
| S4 | 8=(1,1), 9=(1,1), cùng person | 1 | 1 |
| S5 | 6=(0,0), 7=(1,1) | 1 | 1 |
| D1 | 1=(0,0) | 0 | 0 |
| D2 | 14=(1,0) | 0 | 0 |
| D3 | 16=(0,1) | 0 | 0 |
| D4 | 8=(1,0), 9=(0,1) | 0 | 0 |
| D5 | 6=(0,0), 7=(1,0), 17=(0,1) | 0 | 0 |

Kết quả chạy với Codex hỗ trợ viết mã và thử nghiệm đạt **5/5 ca sai, 0/5 ca đúng bị gắn cờ**. Khi tích hợp, đặt kiểm tra hai cờ trước mọi điều kiện về tọa độ hay Visible. Nhờ vậy vẫn phát hiện các dòng Outside đã bỏ tọa độ. Gộp trước khi ghi report để S4 ra đúng một dòng.

CAB-B01 có ví dụ tương ứng ở ảnh 26, annotation 180, điểm 14 có `occluded=1` và `outside=1`. Issue I-O08 liên kết ảnh kiểm và dòng cần sửa.
