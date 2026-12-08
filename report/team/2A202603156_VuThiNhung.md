# Báo cáo cá nhân Day 22 OMS — Vũ Thị Nhung (2A202603156)

## Phần việc phụ trách

- **Phạm vi ảnh & loại nhãn**:
  - **Gán lượt 1 OMS trên ảnh trống (3 ảnh)**: `d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa10.jpg` (`w08`–`w10`).
  - **Sửa prelabel OMS lượt 1 (5 ảnh)**: `d22_wa11.jpg`, `d22_wa12.jpg`, `d22_wa15.jpg`, `d22_wa16.jpg`, `d22_wa17.jpg`.
  - **Gán lượt 1 Pose 17 (4 ảnh)**: `d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg`.
  - **Gán độc lập lần 2 (kiểm chéo cho Cao Thị Thúy Hiền)**: OMS trên `d22_wa13.jpg`.
- **Nhóm việc QC**:
  - Phụ trách rà soát toàn bộ thuộc tính `age`, `can_review` và `belt` trên 20 ảnh tương ứng mục **4** và **5** trong Phiếu QC 4 (`qc/qc_form.csv`).

## Đóng góp và kiểm chéo

- Trên nhóm ảnh sửa prelabel `w11, w12, w15, w16, w17`: phát hiện và sửa lỗi `seat=S1` thành `S3` cùng người lớn bị bỏ sót tại `S5` ở `d22_wa11.jpg`; đổi hai đồ vật bị gán sai thành người sang `item` (thùng carton ở `d22_wa12.jpg` `S5` và túi xách đen ở `d22_wa16.jpg` `S3`); đổi nhãn `adult -> child` kèm bổ sung `child_seat` ở `d22_wa15.jpg` (`S5`); bổ sung trẻ bị thiếu trên ghế xanh ở `d22_wa17.jpg` (`S3`).
- Thực hiện gán Pose 17 điểm đúng quy tắc trái/phải theo ảnh (chẵn = phải ảnh, lẻ = trái ảnh) cho 5 người trên `w08` (2 người), `w09` (1 người nghiêng phải), `w13` (trẻ sơ sinh `S3`) và `w20` (trẻ `S5`).
- Gán độc lập lần 2 OMS trên `d22_wa13.jpg` để đối chiếu với bản lượt 1 của Cao Thị Thúy Hiền, xác nhận trẻ sơ sinh mặc yếm xanh nằm trong `child_seat` tại `S3` (`age=child`, `belt=unknown`, `can_review=true`) và căn lại biên túi xách `item` tại `S5`.
- **Ca tiêu biểu đã giải quyết**: Rà soát chuẩn hóa nhãn `belt` và xử lý cờ `R_CHILD_REVIEW_FLAG` ở `d22_wa15.jpg` (`74ee075b719f8332-b2`) và `d22_wa17.jpg` (`1de5b86e08166adf-b1`). Sau khi chạy checker trên lượt `before`, phát hiện hai box trẻ mới sửa từ prelabel chưa bật `can_review=true` và `d22_wa12.jpg` (`aa8c7f45444d6f79-b1`) còn thiếu trường `belt` (`E_SCHEMA`). Đã phối hợp cùng Reviewer cập nhật `can_review=true` cho đủ 8/8 trẻ và điền `belt=unknown` cho `d22_wa12.jpg` do vùng ngực-hông tối đặc không quan sát được dây đai.

## Bằng chứng

- **Ảnh & mã annotation**:
  - OMS: `d22_wa08.jpg` (`2e0451039b057f52-b1..b3`), `d22_wa10.jpg` (`97140d707cb88cbb-b1`, `b2`), `d22_wa11.jpg` (`865da63d190cf090-b1`, `b2`), `d22_wa12.jpg` (`aa8c7f45444d6f79-b1`, `b2`), `d22_wa15.jpg` (`74ee075b719f8332-b1..b3`), `d22_wa16.jpg` (`733b1d15820c5582-b1`, `b2`), `d22_wa17.jpg` (`1de5b86e08166adf-b1..b3`).
  - Pose 17 & gán độc lập: `d22_wa08.jpg` (`2e0451039b057f52-p1`, `p2`), `d22_wa09.jpg` (`bfbfd55b1e3ce714-p1`), `d22_wa13.jpg` (`a227a59d85cedf62-b1`, `p1`), `d22_wa20.jpg` (`693a2f20979fcd5f-p1`).
- **Tệp log & báo cáo**: [qc_form.csv](../../qc/qc_form.csv) (mục 4, 5), [review_log.csv](../../qc/review_log.csv), `reports/before/issues.csv` và `reports/after/issues.csv`.
