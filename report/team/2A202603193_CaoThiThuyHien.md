# Báo cáo cá nhân Day 22 OMS — Cao Thị Thúy Hiền (2A202603193)

## Phần việc phụ trách

- **Phạm vi ảnh & loại nhãn**:
  - **Sửa prelabel OMS lượt 1 (5 ảnh)**: `d22_wa13.jpg`, `d22_wa14.jpg`, `d22_wa18.jpg`, `d22_wa19.jpg`, `d22_wa20.jpg`.
  - **Gán độc lập lần 2 (kiểm chéo cho Vũ Thị Nhung)**: OMS trên `d22_wa08.jpg` và Pose 17 trên `d22_wa08.jpg`.
- **Vai trò Reviewer & QC**:
  - Đối chiếu toàn bộ 5 cặp ảnh OMS gán độc lập (`w08`, `w11`, `w13`, `w15`, `w17`) và 3 cặp ảnh Pose 17 gán độc lập (`w08`, `w13`, `w20`), phân xử bất đồng và chốt bản cuối vào `exports/after/`.
  - Phụ trách kiểm tra mục **1, 2, 7** của Phiếu QC 4 (`qc/qc_form.csv`) và tổng hợp nhật ký `qc/review_log.csv`.

## Đóng góp và kiểm chéo

- Trên 5 ảnh prelabel phụ trách (`w13, w14, w18, w19, w20`): bổ sung 3 trẻ em bị bỏ sót trong prelabel ở `d22_wa13.jpg` (`S3`), `d22_wa18.jpg` (`S3`) và `d22_wa20.jpg` (`S5`); xóa box `person` bị nhân đôi trên cùng ghế `S3` ở `d22_wa14.jpg` (`R_DUP_SEAT`); đổi ba lô đỏ bị gán nhầm thành `person` sang `item(seat=S3)` và bổ sung `belt=not_fastened` kèm mở rộng biên khuỷu tay phải cho người lớn ở `d22_wa19.jpg` (`S5`).
- Kiểm tra chéo mức độ đầy đủ của toàn bộ `person` và `child_seat` (kể cả ghế trống) trên 20 ảnh cho mục 1 & 2 Phiếu QC 4; kết hợp kiểm tra tăng sáng vùng tối để xác nhận bổ sung `child_seat` trống tại `S3` trên `d22_wa09.jpg` (`bfbfd55b1e3ce714-b1`).
- **Ca tiêu biểu đã giải quyết**: Phân xử bất đồng giữa hai bản gán độc lập trên `d22_wa08.jpg` (`2e0451039b057f52-b1`, trẻ ngồi ghế xanh tại `S3`). Bản lượt 1 gán `belt=unknown` và biên trái chưa ôm hết mũi giày (`xtl=110`), trong khi bản gán độc lập lần 2 gán `belt=not_fastened` (`xtl=106`). Khi phóng lớn ảnh gốc, thấy rõ dây an toàn màu đỏ của xe buông thẳng dọc lưng ghế sau `child_seat` `S3` và không có dây vắt qua áo kẻ sọc của trẻ, nên chốt `belt=not_fastened`, `xtl=106.0`, `can_review=true` và ghi nhận đầy đủ vào `qc/review_log.csv`.

## Bằng chứng

- **Ảnh & mã annotation**:
  - Sửa prelabel: `d22_wa13.jpg` (`a227a59d85cedf62-b1..b3`), `d22_wa14.jpg` (`16596c5ce08d9d01-b1`), `d22_wa18.jpg` (`a9386ad6dd959ee4-b1..b3`), `d22_wa19.jpg` (`d040befb22eec86a-b1`, `b2`), `d22_wa20.jpg` (`693a2f20979fcd5f-b1..b3`).
  - Gán độc lập & Review: `d22_wa08.jpg` (`2e0451039b057f52-b1`, `p1`, `p2`), `d22_wa05.jpg` (duyệt bỏ skeleton `R_SCOPE`), `d22_wa09.jpg` (`bfbfd55b1e3ce714-b1`), `d22_wa15.jpg` (`74ee075b719f8332-b2`), `d22_wa17.jpg` (`1de5b86e08166adf-b1`).
- **Tệp log & báo cáo**: [qc_form.csv](../../qc/qc_form.csv) (mục 1, 2, 7), [review_log.csv](../../qc/review_log.csv), `reports/compare/compare.json` và [group_report.md](group_report.md).
