# Phân công Day 23 · Cabin Data QC · Nhom999

- Level và ca: L2, ca chiều (class-b)
- Fork: https://github.com/longnguyen3204/K5-L23-Day23-Nhom999-Cabin-Data-QC (public)

## Thành viên và mảng phụ trách

| STT | Họ tên | MSSV | Vai trò | Mảng |
|---:|---|---|---|---|
| 1 | Nguyễn Nhân Thành Long | 2A202603310 | Trưởng nhóm, tích hợp | Hồ sơ (TODO-1, 2), `main()`, Ô 4, nộp bài |
| 2 | Cao Quý Bình | 2A202604044 | Phụ trách DMS | DMS (TODO-3, 4, 5) |
| 3 | Hoàng Quang Trường | 2A202603347 | Phụ trách OMS | OMS (TODO-6, 7), `prompt_ai.md` |

## Chi tiết từng người

### 1. Nguyễn Nhân Thành Long (2A202603310): Hồ sơ và tích hợp

- **Setup:** tạo fork public, mời Bình và Trường vào làm cộng tác viên, tạo `.venv`, chạy bản gốc trên lô luyện rồi ghi lại số liệu ban đầu (khoảng 30 cờ, precision khoảng 27%, recall khoảng 31%).
- **Script:**
  - TODO-1 `todo1_hoso_phieu`: các mã `thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi`, `phieu_khong_hop_le`. Bỏ qua ảnh synthetic. Sau khi xong thì gỡ lời gọi `hoso_thieu_phieu_co_ban` trong `main()`.
  - TODO-2 `todo2_hoso_chia_tap_ma_tran`: các mã `synth_trong_test`, `ro_ri_nguoi`, `o_thieu`.
  - Viết code trong `src/qc_hoso.py`. Chỉ một mình Long sửa `main()`.
- **Tích hợp:** gộp code của cả nhóm, chạy `cham_report` trên lô luyện cho đến khi đạt recall ≥80% và precision ≥70% (mục tiêu 85% / 75%). Sau đó sinh `ket-qua/report_CAB-B01.csv` và **chốt script**.
- **Xác nhận cờ:** khoảng 5 cờ hồ sơ trong `issue_list.csv`, ghi tên bảng, khóa dòng và cột.
- **Kiểm chéo:** soát các cờ OMS của Trường.
- **Báo cáo:** Ô 4 `report/team/group_report.md` (gộp phần DMS của Bình và phần OMS của Trường) và quyết định lô Release / Hold / Rework kèm mã issue. Điền `TEAM.md`.
- **Nộp:** chạy lại script, xem `git status`, rồi commit và push. Soát đủ các tệp theo `SUBMISSION.md`.
- **Điểm cộng (nếu kịp):** `tuychon_danh_tinh_nang_cao`.

### 2. Cao Quý Bình (2A202604044): DMS

- **Script** (viết trong `src/qc_dms.py`):
  - TODO-3 `todo3_dms_su_kien_vs_frame`: các mã `su_kien_vs_frame`, `frame_thieu_su_kien`, `gia_tri_khong_hop_le`, `chong_lan`.
  - TODO-4 `todo4_dms_ear`: mã `ear_vs_nhan`. **Ngưỡng EAR tính theo từng clip**, vì người đeo kính có EAR thấp hơn.
  - TODO-5 `todo5_bai3_cau_truc`: các mã `trung_point_id`, `thieu_skeleton`, `occ_va_out`, `dao_trai_phai`. Trái/phải tính theo ảnh.
- **Tự kiểm:** chạy `cham_report` trên lô luyện, xem các mã DMS, rồi báo số liệu precision/recall cho Long.
- **Xác nhận cờ:** khoảng 6 cờ DMS trên lô chấm. Chụp ảnh bằng `xem.py dms` / `xem.py ear` và lưu vào `ket-qua/issue/`. Với cờ theo đoạn frame, chọn một frame nằm trong đoạn để mở.
- **Kiểm chéo:** soát các cờ hồ sơ của Long.
- **Báo cáo:** gửi Long đoạn DMS cho Ô 4 (số cờ, cách chọn mẫu, phần có thể bỏ lọt).
- **Điểm cộng (nếu kịp):** `tuychon_dms_mar_kich_ban`, `tuychon_bai3_vi_tri`.

### 3. Hoàng Quang Trường (2A202603347): OMS

- **Script** (viết trong `src/qc_oms.py`):
  - TODO-6 `todo6_bai2_mat_na`: các mã `thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung`.
  - TODO-7 `todo7_bai4_pose`: các mã `thieu_pose`, `pose_occ_out`, `pose_thieu_scope`, `pose_dao_lr`. L = số lẻ = bên trái ảnh.
  - Lấy vùng ghế từ `so_do_ghe.json` của lô (ở camera này S1 và S3 nằm bên phải ảnh). Box trẻ em có `can_review=true` là hợp lệ, **không gắn cờ**.
- **Tự kiểm:** chạy `cham_report` trên lô luyện, xem các mã OMS, rồi báo số liệu cho Long.
- **Xác nhận cờ:** **toàn bộ cờ OMS mức `cao`** (bắt buộc) và vài cờ mặt nạ/pose. Chụp ảnh bằng `xem.py oms` và lưu vào `ket-qua/issue/`.
- **Kiểm chéo:** soát các cờ DMS của Bình.
- **Báo cáo:** viết `ket-qua/prompt_ai.md` theo mẫu `mau/prompt_ai.md` (chọn một quy tắc OMS, thử 5 ca sai, 5 ca đúng, ghi kết quả). Gửi Long đoạn OMS cho Ô 4.
- **Điểm cộng (nếu kịp):** `tuychon_oms_nang_cao`.

## Việc chung của cả ba người

- Báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` theo mẫu `mau/bao_cao_ca_nhan.md`.
- Ô 5: chép `mau/tu_cham.csv` thành `local/tu_cham_<MSSV>.csv`, rồi **mỗi người tự nộp riêng** trên LMS.
- **Mỗi người tự nộp** URL fork public trên LMS bằng tài khoản cá nhân.

## Thứ tự làm

| Bước | Việc | Người |
|---:|---|---|
| 1 | Fork, setup, chạy bản gốc trên lô luyện | Long |
| 2 | Làm TODO song song trên lô luyện | Cả ba |
| 3 | Gộp code, chạy cho đến khi đạt ngưỡng trên lô luyện | Long |
| 4 | Sinh `report_CAB-B01.csv`, chốt script | Long |
| 5 | Xác nhận cờ của mảng mình, kiểm chéo, điền `issue_list.csv` (≥20 cờ) | Cả ba |
| 6 | Tổng hợp Ô 4 và quyết định lô, viết `prompt_ai.md` | Long, Trường |
| 7 | Báo cáo cá nhân, Ô 5, soát fork, push và nộp | Cả ba, Long soát cuối |

**Hạn:** trước buổi Day 24. Ca chiều nộp trước 11:59 ngày hôm sau ngày lab (GMT+7), hoặc theo mốc LMS nếu mốc đó đến trước.

## Quy ước làm việc

- Mỗi người chỉ sửa file `src/qc_<mảng>.py` của mình. Hàm `todoN_*` trong `kiem_cabin.py` chỉ gọi sang file đó.
- Không sửa dữ liệu trong `lo/` và `luyen/`, vì Coach sẽ chạy lại trên bản chuẩn.
- Sau khi chốt script ở bước 4, không sửa script nữa, để `issue_list.csv` khớp với report.
- Chỉ dùng đáp án CAB-L01 để tự luyện. Mở ảnh xem rồi mới quyết định, không sửa hàng loạt theo cờ.
