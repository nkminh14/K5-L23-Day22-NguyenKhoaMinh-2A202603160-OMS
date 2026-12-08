# Công cụ hỗ trợ QC Bonus — `src/cross_task_audit.py`

Công cụ kiểm chéo tự động giữa hai tệp xuất CVAT XML (`oms.xml` và `pose.xml`) trên bộ ảnh của ca (`class-a`), giải quyết 3 điểm mù mà checker mặc định không tự kiểm trên ảnh:

1. **Đối chiếu bao phủ `person` ↔ `skeleton` trên 8 ảnh `pose_required`**: Phát hiện mọi box `person` trong ảnh yêu cầu Pose nhưng không có skeleton tương ứng cùng `seat` (`A_POSE_MISSING_NEEDS_SCOPE_NOTE`) để nhóm kiểm tra và ghi rõ bằng chứng `OUT_OF_SCOPE` (như ca `d22_wa05.jpg` `S3`), cũng như phát hiện skeleton mồ côi không có box `person` (`A_ORPHAN_SKELETON`).
2. **Kiểm tra cặp `person(age=child)` ↔ `child_seat` cùng mã ghế**: Báo `A_CHILD_WITHOUT_SEAT_BOX` nếu gán trẻ nhưng quên gán box `child_seat` tại ghế đó (như lỗi prelabel ở `d22_wa15.jpg` `S5`).
3. **Phát hiện ảnh cabin thiếu sáng (`mean_luma < 32.0`)**: Tính độ chói trung bình ITU-R BT.601 trên từng ảnh JPEG để liệt kê các ảnh tối đặc (`d22_wa05.jpg`, `d22_wa09.jpg`, `d22_wa10.jpg`, `d22_wa12.jpg`, `d22_wa16.jpg`) cần tăng sáng kiểm tra thủ công, giúp tránh bỏ sót `child_seat` trống trong bóng tối (như `d22_wa09.jpg` `S3`).

## Lệnh chạy lại

```powershell
.\.venv\Scripts\python.exe -m src.cross_task_audit --oms exports/after/oms.xml --pose exports/after/pose.xml --manifest qc/pack_manifest.jsonl --images-dir data/images --out reports/after/cross_audit.json
.\.venv\Scripts\python.exe -m pytest -q tests/test_cross_task_audit.py
```
