# Báo cáo cá nhân Day 22 OMS — Nguyễn Khoa Minh (2A202603160)

## Phần việc phụ trách

- **Phạm vi ảnh & loại nhãn**:
  - **Gán lượt 1 OMS (7 ảnh trống)**: `d22_wa01.jpg`–`d22_wa07.jpg` (`w01`–`w07`).
  - **Gán lượt 1 Pose 17 (4 ảnh)**: `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg`.
  - **Gán độc lập lần 2 (kiểm chéo cho Vũ Thị Nhung)**: OMS trên `d22_wa11.jpg`, `d22_wa15.jpg`, `d22_wa17.jpg` và Pose 17 trên `d22_wa13.jpg`, `d22_wa20.jpg` (thực hiện độc lập trên ảnh gốc trước khi bàn giao cho Reviewer).
- **Nhóm việc kỹ thuật & QC**:
  - Thiết lập môi trường `.venv`, chạy `install-pack` gói `class-a`, phát triển công cụ kiểm chéo bonus `src/cross_task_audit.py` + unit test, chạy `normalize`, `check`, `compare`, `strip-metadata`.
  - Phụ trách kiểm tra mục **3, 6, 8** trong Phiếu QC 4 (`qc/qc_form.csv`).

## Đóng góp và kiểm chéo

- Hoàn thành gán mới `person` và `child_seat` trên `w01`–`w07`, đảm bảo gán đủ hai ghế trẻ em trống ở `d22_wa06.jpg` (`S3`) và `d22_wa07.jpg` (`S3`) cùng hai ca trẻ ngồi ghế chuyên dụng ở `d22_wa04.jpg` và `d22_wa05.jpg`.
- Gán độc lập lần 2 cho `w11`, `w15`, `w17` (OMS) và `w13`, `w20` (Pose 17), giúp phát hiện cờ `can_review=true` còn thiếu trên box trẻ ở `d22_wa15.jpg` (`S5`) và `d22_wa17.jpg` (`S3`), cũng như đối chiếu trạng thái `occluded` của điểm tai phải ảnh (`ID 4`) ở `d22_wa20.jpg`.
- Viết công cụ `src/cross_task_audit.py` tự động lọc các ảnh cabin tối (`mean_luma < 20`), qua đó hỗ trợ phát hiện `child_seat` trống trong vùng tối đặc ở `d22_wa09.jpg` (`S3`, mã `bfbfd55b1e3ce714-b1`) bị sót ở lượt `before`.
- **Ca tiêu biểu đã giải quyết**: Xử lý cảnh báo `R_SCOPE` trên `d22_wa05.jpg` (`ccd364e53932983f-p1`, trẻ sơ sinh nằm ngược trong nôi tối tại `S3`). Sau khi kiểm tra trên ảnh gốc, xác nhận chỉ quan sát được 4 khớp chân dưới (`< 6/17` điểm `visible`), vùng đầu và thân bị bóng tối/thành nôi che khuất nên thống nhất với Reviewer lược bỏ skeleton trong `exports/after/pose.xml` nhưng giữ nguyên box `person(age=child, can_review=true)` và `child_seat` trong `exports/after/oms.xml`.

## Bằng chứng

- **Ảnh & mã annotation**:
  - Lượt 1: `d22_wa01.jpg` (`4dd4babc76e23466-b1`, `4dd4babc76e23466-p1`), `d22_wa03.jpg` (`9a8d59567e9aa209-p1`, `9a8d59567e9aa209-p2`), `d22_wa04.jpg` (`7fceb871ac636a18-b1`, `7fceb871ac636a18-p1`), `d22_wa05.jpg` (`ccd364e53932983f-b1`), `d22_wa06.jpg` (`27536920911a2cff-b1`), `d22_wa07.jpg` (`22da5db6e05d25b9-b1`).
  - Gán độc lập lần 2 & kiểm chéo: `d22_wa09.jpg` (`bfbfd55b1e3ce714-b1`), `d22_wa11.jpg` (`865da63d190cf090-b1`, `b2`), `d22_wa13.jpg` (`a227a59d85cedf62-p1`), `d22_wa15.jpg` (`74ee075b719f8332-b2`, `b3`), `d22_wa17.jpg` (`1de5b86e08166adf-b1`), `d22_wa20.jpg` (`693a2f20979fcd5f-p1`).
- **Tệp log & báo cáo**: [qc_form.csv](../../qc/qc_form.csv) (mục 3, 6, 8), [review_log.csv](../../qc/review_log.csv), [group_report.md](group_report.md), [cross_task_audit.py](../../src/cross_task_audit.py).
