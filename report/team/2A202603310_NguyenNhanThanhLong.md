# Báo cáo cá nhân · Day 23

- MSSV: **2A202603310**
- Họ và tên: **Nguyễn Nhân Thành Long**
- Tên nhóm: **Nhom999 · L2 ca chiều**
- Vai trò: **Trưởng nhóm · Hồ sơ và tích hợp**

## Phần việc và bằng chứng

- **Phân công:** chia việc theo ba phần dữ liệu (hồ sơ, DMS, OMS) trong [PHAN_CONG.md](../../PHAN_CONG.md) và [TEAM.md](../../TEAM.md). Mỗi người viết mô-đun riêng trong `src/` để tránh xung đột khi gộp.
- **TODO-1 · phiếu đồng ý** ([src/qc_hoso.py](../../src/qc_hoso.py)):
  - Chỉ kiểm clip thật, vì synthetic không có người thật nên không cần phiếu.
  - Bắt bốn loại lỗi: thiếu phiếu, mã phiếu không tồn tại, phiếu của người khác, phiếu không hợp lệ (thiếu một trong 6 ô tick, người tick không phải người tham gia, phiếu đã rút).
  - Đã bỏ checker thiếu phiếu cơ bản khỏi `main()`. Checker này cờ nhầm 21 dòng synthetic trên lô luyện.
- **TODO-2 · chia tập và ma trận:**
  - Bắt synthetic nằm trong tập test.
  - Bắt người có clip ở cả train và test.
  - Đếm ma trận phủ theo clip thật, với (phụ kiện của người, light) so với `muc_tieu.json`.
- **(+) Danh tính nâng cao:**
  - Bắt tên viết thường kiểu `tran.thi.binh_...`, toạ độ không kèm chữ GPS, và biển số kiểu `30A-512.34`.
  - Không cờ "GPS tắt" và không cờ lại những gì checker cơ bản đã bắt.
  - Đã thử regex trên 5 chuỗi sai và 5 chuỗi đúng. Lần đầu bắt nhầm `dms_ho_so` ("hồ sơ"), nên đã sửa thành chỉ nhận họ đứng đầu tên file.
- **Tích hợp:**
  - Review và gộp PR OMS của Trường và PR DMS của Bình. Trước khi gộp, chạy thử grader trên nhánh của từng bạn và góp ý sửa cờ nhầm.
  - Kết quả cuối trên lô luyện: precision 96,3%, recall 100% (26/26) phần bắt buộc. Ban đầu bản gốc chỉ đạt 26,7% / 30,8%.
- **Issue hồ sơ:**
  - 15 issue I-H01–I-H15 trong [ket-qua/issue_list.csv](../../ket-qua/issue_list.csv). Mỗi issue ghi bảng, dòng hoặc khoá, và cột.
  - Ma trận được đếm lại độc lập bằng script riêng.
- **Ô 4:** tổng hợp số liệu, cách chọn mẫu, rủi ro và quyết định **HOLD** trong [group_report.md](group_report.md).

## Điều rút ra

**Một cờ cần kiểm tay:** cab_2094 bị cờ `phieu_sai_nguoi`, vì manifest ghi người P002 nhưng consent_id là C001, phiếu của P001. Script chỉ biết hai cột không khớp, không biết cột nào sai. Đối chiếu bảng thì thấy mọi clip khác của P002 đều dùng C002. Vì vậy khả năng cao consent_id gõ nhầm, nhưng vẫn phải mở clip xác nhận người trong hình là P002 rồi mới sửa. Nếu người trong clip là P001 thì phải sửa person_id, và khi đó cờ rò rỉ train/test của P002 (I-H08) cũng thay đổi theo.

**Một lỗi có thể bỏ lọt:** checker danh tính cơ bản chỉ tìm dạng `Ho_Ten` viết hoa và chữ "GPS". Khi đọc toàn bộ ghi_chu và tên file lạ, tôi thấy 3 lỗi nó bỏ lọt: tên viết thường, toạ độ không có chữ GPS, biển số xe. Tôi đã viết quy tắc nâng cao để bắt lại cả 3. Dù vậy, danh tính có thể còn ở dạng khác các mẫu đã mã hoá, nên với hồ sơ vẫn cần một lượt người đọc toàn bộ cột tự do như ghi_chu, không chỉ dựa vào regex.
