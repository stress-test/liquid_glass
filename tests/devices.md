# Kiểm thử trên điện thoại

Ghi lại mã commit, phiên bản Mochy, có dùng bản vá Android hay không, mẫu máy, Android, tần số màn hình, chất lượng blur và trạng thái tiết kiệm pin. Chỉ dùng ảnh và thông tin bài hát có thể chia sẻ với nhóm.

| Thao tác | Kết quả cần quan sát |
|---|---|
| Cài ZIP mới rồi cập nhật cùng ID | Một module Liquid glass, trang nền đen, mở được cài đặt |
| Di chuyển tab qua lại trên danh sách đang cuộn | Kính bám đúng vị trí, nhãn rõ, thả tay chọn đúng trang |
| Cuộn nhanh rồi đổi hướng | Tab thu gọn và mở lại, mini player không đè lên nút tìm kiếm |
| Đổi bài, tạm dừng, phát lại, xoay màn hình | Ảnh bìa cập nhật, ba nút đúng chức năng, mỗi lần bấm chỉ kích hoạt một lần |
| Kéo trình phát lên, dừng giữa đường rồi kéo xuống | Không nháy nền hay mất bìa. Ghi khác biệt giữa Mochy gốc và app đã vá |
| Đặt Drag refraction về 0, tắt Glass buttons, đổi giao diện | Tắt được hiệu ứng và khôi phục cử chỉ bình thường |
| Mở New, tìm kiếm, lời bài hát, hàng đợi và menu | Trang đúng, quay lại được và ứng dụng không thoát |

## Đo hiệu năng

Lặp lại một chuỗi cử chỉ 10 lần trên cùng độ sáng và tần số quét. Ghi thời gian khung hình p50, p95 và số khung hình trễ từ Android Studio Profiler hoặc Perfetto. So với bản 2.8.0 trên cùng máy. Đừng lấy tốc độ video xem thử làm kết quả đo.

| Commit | Máy và bản app | Thao tác | p50 (ms) | p95 (ms) | Khung trễ / tổng | Kết quả và bằng chứng |
|---|---|---|---|---|---|---|
| | | | | | | |
