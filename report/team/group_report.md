# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

- **Ca học và mã gói đề**: Ca sáng — gói `class-a` (`d22_wa01.jpg` đến `d22_wa20.jpg`, kích thước gốc `960×640`, đối chiếu SHA-256 trong [pack_manifest.jsonl](../../qc/pack_manifest.jsonl)).
- **Seat map áp dụng**: `zoe_rear_v1` ([zoe_rear.json](../../config/seat_maps/zoe_rear.json)) cho góc camera hàng ghế sau xe Renault Zoe (`sviro_zoe_rear`):
  - `S1` (ghế lái) và `S2` (ghế phụ trước): `not_present` — camera không quan sát hàng ghế trước, mọi nhãn gán `S1`/`S2` đều là lỗi `E_SEAT_LAYOUT` (đã sửa lỗi `S1 -> S3` trong prelabel của `d22_wa11.jpg`).
  - `S3` (ghế trái ảnh), `S4` (ghế giữa băng sau), `S5` (ghế phải ảnh): `observable`. Quy tắc xác định ghế dựa trên vị trí hông đặt lên đệm ghế. Trong 20 ảnh của `class-a`, băng giữa `S4` đều trống; toàn bộ người, ghế trẻ em và đồ vật đặt tại `S3` hoặc `S5`.
- **Nguồn và giấy phép dữ liệu**: Bộ dữ liệu tổng hợp **SVIRO** (DFKI — Renault Zoe RGB wholeImage, `capture_kind=synthetic`), giấy phép **CC BY-NC-SA 4.0** ([SVIRO.md](../../data/licenses/SVIRO.md), [DATA_USAGE.md](../../docs/DATA_USAGE.md)). Ảnh render cabin, không có hành khách hay trẻ em thật (`real_child_support=0`). Nhóm tuân thủ quy định chỉ lưu tệp XML/CSV/báo cáo trên fork public, giữ toàn bộ ảnh JPEG `d22_wa*.jpg` và `work_noisy.xml` cục bộ trên máy.

## Before/after và ca khó

- **Tổng hợp kết quả chạy checker trước và sau review** (`reports/compare/compare.json`):
  - **Before (`exports/before/`)**: `20` ảnh, `41` box OMS, `10` skeleton Pose · **`n_error = 1`**, **`n_review = 10`**.
  - **After (`exports/after/`)**: `20` ảnh, `41` box OMS (`22` `person`, `14` `child_seat`, `5` `item`), `9` skeleton Pose · **`n_error = 0`**, **`n_review = 8`** (cả 8 mục `REVIEW` còn lại đều là `R_PENDING` hợp lệ do bật `can_review=true` trên 8 box `age=child`).

- **Xử lý lỗi Prelabel (`w11`–`w20`) và đối chiếu Gán độc lập lần 2**:
  - **OMS gán độc lập lần 2 (`w08`, `w11`, `w13`, `w15`, `w17`)**:
    - `d22_wa08.jpg` (`2e0451039b057f52-b1`, trẻ tại `S3`): Lượt 1 gán `belt=unknown`, lượt 2 gán `belt=not_fastened` và mở rộng nhẹ biên trái ôm mũi giày. Reviewer kiểm ảnh gốc thấy dây đai đỏ treo dọc sau ghế booster `S3`, không vắt qua ngực trẻ nên chốt `belt=not_fastened`, `can_review=true`.
    - `d22_wa11.jpg`: Sửa `865da63d190cf090-b1` từ `seat=S1` (`E_SEAT_LAYOUT`) sang `S3`, bổ sung người lớn bị thiếu tại `S5` (`865da63d190cf090-b2`, `belt=not_fastened`) thống nhất giữa hai lượt gán độc lập.
    - `d22_wa13.jpg`: Prelabel chỉ có túi xách `S5` và `child_seat` `S3`, bỏ sót trẻ sơ sinh. Hai bản gán độc lập cùng bổ sung `person(seat=S3, age=child, belt=unknown, can_review=true)` (`a227a59d85cedf62-b1`) và nới biên `item` `S5` ôm trọn quai/mép túi.
    - `d22_wa15.jpg`: Prelabel gán nhầm trẻ ngồi ghế booster xanh ở `S5` thành `adult` và thiếu `child_seat`. Lượt `before` đã đổi sang `age=child` nhưng quên bật `can_review` (checker báo `R_CHILD_REVIEW_FLAG` trên `74ee075b719f8332-b2`); Reviewer đối chiếu bản độc lập, bật `can_review=true` và giữ đủ `child_seat` `S5` (`74ee075b719f8332-b3`).
    - `d22_wa17.jpg`: Bổ sung trẻ bị thiếu trên ghế xanh `S3` (`1de5b86e08166adf-b1`) và xử lý cờ `R_CHILD_REVIEW_FLAG` bằng cách bật `can_review=true` ở bản `after`.
  - **Các ca sửa lỗi Prelabel & ảnh tối khác**:
    - `d22_wa09.jpg`: Ảnh cabin rất tối (độ sáng trung bình ~17/255). Ở lượt `before`, người gán bỏ sót nôi trẻ em trống màu tối đặt tại `S3`. Khi chạy công cụ kiểm tra ảnh tối (`src/cross_task_audit.py`) và tăng sáng kiểm tra theo mục 2 Phiếu QC 4, Reviewer phát hiện và bổ sung `child_seat(seat=S3, occluded=1)` (`bfbfd55b1e3ce714-b1`).
    - `d22_wa12.jpg`, `d22_wa16.jpg`, `d22_wa19.jpg`: Prelabel gán nhầm thùng carton (`wa12` `S5`), túi xách đen (`wa16` `S3`) và ba lô đỏ (`wa19` `S3`) thành `person(adult, fastened)`. Đã đổi cả 3 sang `item` đúng ghế, đồng thời sửa lỗi `E_SCHEMA: missing belt` cho `person` ở `wa12` `S3` (`belt=unknown` do tối) và `wa19` `S5` (`belt=not_fastened`).
    - `d22_wa14.jpg`: Xóa box `person` bị nhân đôi trên cùng ghế `S3` (`R_DUP_SEAT` ở `before`).
    - `d22_wa18.jpg`, `d22_wa20.jpg`: Bổ sung box `person(age=child, can_review=true)` bị bỏ sót trong nôi `S3` (`wa18`: `a9386ad6dd959ee4-b1`) và ghế trẻ em `S5` (`wa20`: `693a2f20979fcd5f-b2`).

- **Pose 17 điểm, đối chiếu gán độc lập (`w08`, `w13`, `w20`) và ca chưa đủ scope**:
  - Tuân thủ quy ước ID theo tọa độ ảnh: `1` là mũi, **ID chẵn (`2..16`) là bên phải ảnh**, **ID lẻ (`3..17`) là bên trái ảnh**; các khớp khuất khỏi cạnh dưới ảnh (như cổ chân `16, 17` của người lớn ở `wa01`, `wa03`, `wa08`, `wa09`) đặt `outside=1`.
  - **Trường hợp chưa đủ scope (`OUT_OF_SCOPE` / `R_SCOPE`) — `d22_wa05.jpg` (`S3`)**:
    - Ở lượt `before` (`ccd364e53932983f-p1`), người gán thử chấm skeleton cho trẻ sơ sinh nằm ngược trong nôi tối tại `S3` nhưng chỉ quan sát được `4` khớp dưới (2 gối `14, 15` và 2 cổ chân đi tất `16, 17`), vùng đầu và thân chìm hoàn toàn trong bóng tối và bị thành nôi/đai che, dẫn tới cảnh báo `R_SCOPE` (`head evidence but fewer than 6 visible points`).
    - Theo [GUIDELINE.md](../../docs/GUIDELINE.md) (yêu cầu $\ge 6/17$ điểm `visible` kèm ít nhất 1 mốc đầu `ID 1–5`), Reviewer xác nhận ca này **chưa đủ căn cứ vẽ skeleton**, nên bỏ skeleton khỏi `exports/after/pose.xml` (vẫn giữ thẻ `<image name="d22_wa05.jpg">` trong `pose.xml` và giữ nguyên box `person(child, can_review=true)` + `child_seat` trong `exports/after/oms.xml`).
  - **Ca nghiêng người khó (`wa03` `S3` và `wa09` `S5`) & bất đồng Pose độc lập (`wa20` `S5`)**:
    - `d22_wa03.jpg` (`S3`) và `d22_wa09.jpg` (`S5`): Người lớn cúi nghiêng mạnh khiến mũi/mắt khuất ra ngoài hoặc quay đi (`outside`), nhưng vẫn còn mốc tai (`ID 4` occluded ở `wa03` `S3`; `ID 5` visible ở `wa09` `S5`) và đạt $\ge 6$ khớp thân/tay/chân `visible` nên giữ skeleton đầy đủ 17 ID.
    - `d22_wa20.jpg` (`693a2f20979fcd5f-p1`, `S5`): Hai bản pose độc lập lệch trạng thái điểm `ID 4` (tai phải ảnh của trẻ bị tóc/gối tựa che nhẹ); Reviewer chốt `occluded=1` ở bản `after`.

## QC và quyết định bàn giao

- **Hồ sơ QC**:
  - Phiếu QC 4 (8 câu hỏi kèm mã ảnh và `annotation_uid` làm bằng chứng): [qc_form.csv](../../qc/qc_form.csv).
  - Nhật ký đối chiếu & sửa lỗi chi tiết (14 mục từ prelabel, checker và gán độc lập): [review_log.csv](../../qc/review_log.csv).
- **Đề xuất quyết định bàn giao: `Release`**
  - **Căn cứ**:
    1. Bản cuối `exports/after/oms.xml` và `exports/after/pose.xml` đạt **`0` `ERROR`** trên toàn bộ kiểm tra schema, tọa độ khung ảnh, seat map `zoe_rear_v1` và liên kết `person` ↔ `skeleton` theo `seat`.
    2. Toàn bộ 8/8 trẻ tổng hợp (`wa04`, `wa05`, `wa08`, `wa13`, `wa15`, `wa17`, `wa18`, `wa20`) và 14/14 ghế trẻ em (kể cả 7 ghế trống, bao gồm ghế tối ở `wa09`) đã được gán đúng lớp, đúng ghế và bật `can_review=true` (không bỏ sót trẻ, không còn `R_CHILD_REVIEW_FLAG`, không có lỗi lặp $\ge 3$ đơn vị cùng kiểu).
    3. Tất cả bất đồng giữa hai lượt gán độc lập (5 ảnh OMS, 3 ảnh Pose) đã được phân xử có bằng chứng hình ảnh, ước lượng tỷ lệ lỗi box $\le 5\%$ và độ chính xác thuộc tính (`label`, `seat`, `age`) đạt $\ge 98\%$ theo tiêu chí `Release` trong [RUBRIC.md](../../RUBRIC.md#release-hold-và-rework).

## Phân công và lệnh chạy lại

- **Danh sách thành viên và phân công (nhóm 3 thành viên được Lab Coach chấp thuận)**:
  - **Nguyễn Khoa Minh (`2A202603160`)**: Setup & công cụ bonus `src/`, gán mới OMS `w01`–`w07`, Pose `w01/w03/w04/w05`, gán độc lập lần 2 OMS (`w11, w15, w17`) & Pose (`w13, w20`), QC mục 3, 6, 8.
  - **Vũ Thị Nhung (`2A202603156`)**: Gán mới OMS `w08`–`w10`, sửa prelabel OMS `w11, w12, w15, w16, w17`, Pose `w08/w09/w13/w20`, gán độc lập lần 2 OMS (`w13`), QC mục 4, 5.
  - **Cao Thị Thúy Hiền (`2A202603193`)**: Reviewer · Sửa prelabel OMS `w13, w14, w18, w19, w20`, gán độc lập lần 2 OMS (`w08`) & Pose (`w08`), phân xử before/after, tổng hợp `review_log.csv`, QC mục 1, 2, 7.
  - Xem chi tiết trong [TEAM.md](../../TEAM.md) và 3 báo cáo cá nhân trong `report/team/` (đảm bảo không thành viên nào tự gán độc lập lần 2 trên ảnh mình đã gán lượt 1).
- **Công cụ hỗ trợ kiểm chéo Bonus (`src/`) & Ghi nhận công cụ/AI theo `RULES.md`**:
  - Nhóm xây dựng thêm công cụ [cross_task_audit.py](../../src/cross_task_audit.py) kèm kiểm thử tự động [test_cross_task_audit.py](../../tests/test_cross_task_audit.py) để kiểm chéo liên kết `person` ↔ `skeleton` trên 8 ảnh `pose_required`, kiểm tra cặp `person(age=child)` ↔ `child_seat` cùng ghế, và phát hiện các ảnh cabin thiếu sáng (`mean_luma < 32`, gồm `wa05`, `wa09`, `wa10`, `wa12`, `wa16`) cần tăng sáng để không sót `child_seat` trống.
  - Ghi nhận theo `RULES.md`: Nhóm có sử dụng trợ lý AI (Antigravity) để hỗ trợ giải thích quy tắc checker, viết script kiểm chéo `src/cross_task_audit.py` + unit test và rà soát định dạng CSV/XML; toàn bộ nhãn trên 20 ảnh được đối chiếu trực tiếp với hình ảnh gốc và guideline của lớp.

- **Các lệnh chạy lại toàn bộ quy trình kiểm tra (từ gốc repo với `.venv`)**:

```powershell
# 1. Chạy bộ unit test (bao gồm cả test công cụ bonus trong src/)
.\.venv\Scripts\python.exe -m pytest -q

# 2. Kiểm tra môi trường preflight
.\.venv\Scripts\python.exe -m oms_lab preflight --config config/lab.yaml

# 3. Chuẩn hóa, chạy checker trên bản before & after và so sánh
.\.venv\Scripts\python.exe -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
.\.venv\Scripts\python.exe -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
.\.venv\Scripts\python.exe -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
.\.venv\Scripts\python.exe -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
.\.venv\Scripts\python.exe -m oms_lab compare --before reports/before --after reports/after --out reports/compare

# 4. Chạy công cụ bonus kiểm chéo OMS <-> Pose17 và cảnh báo ảnh tối
.\.venv\Scripts\python.exe -m src.cross_task_audit --oms exports/after/oms.xml --pose exports/after/pose.xml --manifest qc/pack_manifest.jsonl --images-dir data/images --out reports/after/cross_audit.json

# 5. Làm sạch metadata CVAT và xác thực toàn bộ gói nộp
.\.venv\Scripts\python.exe -m oms_lab strip-metadata
.\.venv\Scripts\python.exe -m oms_lab verify-submission
```
