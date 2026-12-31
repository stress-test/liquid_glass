# Kiểm thử Liquid glass

## Mốc 2.8.0 ngày 31/12/2026

Đã chạy trên bản clone sạch `0cd0db2` với Python 3.12.16, skia-python 144.1, NumPy 2.3.5, Mesa 25.0.7 và llvmpipe (OpenGL ES 3.2) trên Linux. Các phép thử này kiểm tra gói và hình ảnh. Chưa có điện thoại kết nối ADB để đo tốc độ hoặc xác thực cử chỉ trong Mochy.

| Phép thử | Kết quả trên máy tính |
|---|---|
| ZIP phát hành và ZIP dựng lại | Cả hai có 58 tệp, CRC hợp lệ, `manifest.json` ở gốc, nội dung giải nén trùng từng byte |
| `render.py` | 8 shader biên dịch với Skia, 240 cấu hình đạt, ba nút phát đúng thứ tự ở cả hai chiều màn hình khi bật và tắt kính |
| `motion.py` | 41 vị trí tab đi và về, đổi nền, trượt và đảo màu đạt. Kiểm thử bổ sung cho `morph` đạt ở 0%, 18%, 50%, 80%, 100% với hai mức chất lượng |
| `gles.py` | Cả 8 shader chuyển sang GLES 3.0 đều biên dịch và liên kết được trên Mesa |

Hai tệp ZIP có thời gian lưu khác nhau. Lệnh kiểm tra so sánh nội dung từng mục và giữ nguyên gói đã công bố.

- SHA-256 của `releases/Liquid-glass-2.8.0.mochyymodule.zip` là `e82e0ba7ef6c143101923818f543212fe547c9115933d4de0045a2195f9f796b`.
- SHA-256 của bản dựng trong `dist/` là `7c079403a478903d3d63cc407550c8d6d3119646c1207c8872386d6d223ade1b`.

Sau khi cài phụ thuộc theo [README](../README.md), chạy từ gốc dự án.

```bash
python3 -B tools/qa.py --baseline
```

### So sánh với thay đổi của trình phát

Thử riêng bốn shader từ [8d6fc64](https://github.com/stress-test/liquid_glass/commit/8d6fc64) trên cùng môi trường. Cả `motion.py` và `gles.py` đạt. `render.py` báo ba giá trị chưa đạt ngưỡng.

Ghép thử cục bộ thêm [#1 tại 24b55c9](https://github.com/stress-test/liquid_glass/commit/24b55c9) và [#2 tại 6d221c9](https://github.com/stress-test/liquid_glass/commit/6d221c9), gồm cả kiểm thử điều hướng của #2. Kết quả trùng với ba lỗi bên dưới. Năm tab, 41 vị trí kéo hai chiều, 4 lần thả, thao tác gập, 240 cấu hình kính, chuyển động và GLES đều đạt. Manifest vẫn là 2.8.0. Chưa phát hành bản ghép thử này.

| Giá trị đo trên thang 0–255 | 2.8.0 | 8d6fc64 | Điều kiện |
|---|---:|---:|---:|
| Chênh lệch lớn nhất ở mép bìa, bevel 0 | 203 | 25 | > 34 |
| Chênh lệch lớn nhất ở mép bìa, bevel 1 | 235 | 34 | > 34 |
| Alpha lớn nhất ở vai kính | 199 | 43 | > 65 |

Để tái hiện, dùng một bản sao riêng của nhánh QA, lấy bốn tệp dưới đây rồi dựng lại. Lệnh `restore` chỉ dành cho bản sao thử nghiệm sạch.

```bash
git restore --source=8d6fc64 -- src/shaders/cover.agsl src/shaders/shoulder.agsl src/shaders/dawn.agsl src/shaders/flow.agsl
python3 tools/build.py
python3 tests/render.py
python3 tests/motion.py
python3 tests/gles.py
```

## ZIP thử để nhập trực tiếp vào Mochy Music

[Liquid-glass-2.8.1-qa.mochyymodule.zip](../releases/qa/Liquid-glass-2.8.1-qa.mochyymodule.zip) là bản ghép riêng để thử cài mới và cập nhật đè. Dùng **Add from a file** và chọn ZIP nguyên vẹn. Không cần cài app khác. Phần kính theo toàn bộ hành trình trong #4 cần hỗ trợ riêng từ app. Bản ZIP này không thay đổi `src/` của nhánh QA hoặc bản phát hành 2.8.0.

Bản thử dùng các commit trên, giữ ID `liquid_glass` và đặt phiên bản trong gói thử là 2.8.1. Khi nhập tệp, Mochy thêm tiền tố thành `local.liquid_glass` cho cả hai phiên bản. Trong bản ghép thử, đã sửa hướng khúc xạ theo cạnh gần nhất, tăng độ dịch ảnh ở viền bìa và độ sáng vai kính. Các giá trị đo lại lần lượt là **39, 50 và 71**. Bộ kiểm tra ZIP, Skia, chuyển động, điều hướng, GLES và SQL đều đạt. Chưa thử nhập trên điện thoại. Bản phát hành chính thức vẫn chờ các thay đổi nguồn được ghép và người phụ trách #2 xác nhận phiên bản.

SHA-256 của ZIP thử là `382296c212d1934a9735ac3ab8b4a89fa97d8b57537f805ed41145bda7e5fbe2`. Gói có một manifest ở gốc, 49 ảnh PNG và 8 shader. Để dựng lại trên Linux, dùng bản clone riêng có đủ lịch sử các nhánh. Các lệnh chỉ thay đổi bản sao thử trong thư mục tạm.

```bash
set -e
tmp=$(mktemp -d)
git archive 23f396b | tar -x -C "$tmp"
git archive 24b55c9 src/shaders/liquid_glass.agsl | tar -x -C "$tmp"
git archive 6d221c9 src/manifest.json src/shaders/scroll.agsl | tar -x -C "$tmp"
git archive 8d6fc64 src/shaders/cover.agsl src/shaders/shoulder.agsl src/shaders/dawn.agsl src/shaders/flow.agsl | tar -x -C "$tmp"
git show 0cd0db2:tests/render.py > "$tmp/base.py"
git show 6d221c9:tests/render.py > "$tmp/nav.py"
(
  cd "$tmp"
  git merge-file tests/render.py base.py nav.py
  sed -i 's/"version": "2.8.0"/"version": "2.8.1"/' src/manifest.json
  sed -i 's/gap.y-gap.x/gap.x-gap.y/;s/2.1+1.1\*clamp/4.3+1.55*clamp/' src/shaders/cover.agsl
  sed -i 's/0.045+0.19\*sweep/0.075+0.32*sweep/' src/shaders/shoulder.agsl
  python3 -B tools/qa.py
)
cmp "$tmp/dist/Liquid-glass-2.8.1.mochyymodule.zip" releases/qa/Liquid-glass-2.8.1-qa.mochyymodule.zip
```

## Cài đặt trên điện thoại

Dùng máy thử riêng. Ghi commit module, phiên bản Mochy, mã bản vá, mẫu máy, Android, tần số quét, độ sáng, chất lượng blur và trạng thái tiết kiệm pin. Giữ các thông số, bài nhạc và màn hình bắt đầu giống nhau. Chỉ chia sẻ ảnh và thông tin bài hát được phép công bố.

| App tại commit Mochy `079c5e5` | Cài mới 2.8.0 | Cài mới bản tích hợp | Cập nhật từ 2.8.0 |
|---|---|---|---|
| ARM64 FOSS debug gốc | Chưa thử | Chưa thử | Chưa thử |
| ARM64 FOSS debug đã vá | Chưa thử | Chưa thử | Chưa thử |

1. Với mỗi bản app, bắt đầu từ hồ sơ thử chưa có module. Vào Settings → Module Manager → Add modules → Add from a file. Chọn ZIP nguyên vẹn.
2. Để thử cập nhật, đặt Drag refraction thành 0,5 trên 2.8.0 rồi nhập ZIP phiên bản cao hơn cùng ID `liquid_glass` mà không gỡ module. Mở lại app, kiểm tra chỉ có một module, phiên bản mới, giá trị cài đặt và đường dẫn Mochy → Liquid glass.
3. Đặt Drag refraction về 1, bật blur, chọn Liquid glass cho cả thanh dưới và trình phát. Thực hiện các thao tác dưới đây. Ghi số lần lỗi trên 10 lần, hành động ngay trước lỗi, kết quả mong đợi và thực tế, hướng kéo, vị trí dừng và mốc thời gian trong bản ghi.

| Thao tác | Kết quả cần quan sát |
|---|---|
| Rê ngang qua cả 5 tab khi danh sách đang cuộn, đảo chiều rồi thả giữa hai tab | Kính bám theo ngón tay, nhãn rõ, chọn đúng trang |
| Cuộn nhanh rồi đổi hướng | Tab thu gọn và mở lại, mini player không đè lên nút tìm kiếm |
| Đổi bài, tạm dừng, phát lại, xoay màn hình | Bìa cập nhật, ba nút hoạt động đúng một lần cho mỗi lần bấm |
| Kéo trình phát đến 18%, 50%, 80%, giữ rồi kéo ngược, thả nhanh hai chiều | So sánh với hai đầu 0% và 100%. Ghi mốc che nền, nháy sáng, mất bìa hoặc tự đóng |
| Đặt Drag refraction bằng 0, tắt Glass buttons, đổi module và đổi lại | Khôi phục hành vi gốc khi tắt, không còn lớp kính cũ |
| Mở Home, New, Mochy, Library, Search, lời bài hát, hàng đợi và menu | Nền đen, đúng trang, quay lại được, app không thoát |

## Đo trên cùng một máy

Dùng [Perfetto FrameTimeline](https://perfetto.dev/docs/data-sources/frametimeline) trên Android 12 trở lên. Để so sánh với hiệu ứng Android đã vá, dùng Android 13 trở lên. Chạy thử một vòng trước khi ghi. Ghi riêng từng kịch bản cho mỗi tổ hợp app và ZIP, dùng tên tệp riêng. Bắt đầu ở cùng trang và lặp 10 lần trong 60 giây.

- **Tab** — rê qua năm tab, đảo chiều, thả rồi về Home.
- **Cuộn** — cuộn nhanh xuống rồi lên để thu gọn và mở lại thanh dưới.
- **Trình phát** — kéo lên, giữ ở 50% một giây, đảo chiều về 18%, mở hết, kéo xuống và thả nhanh.

```bash
adb shell perfetto --txt -c - -o /data/misc/perfetto-traces/liquid.pftrace < tests/frames.pbtxt
adb pull /data/misc/perfetto-traces/liquid.pftrace 280-stock-player.pftrace
```

Mở bản ghi bằng Perfetto, chạy [frames.sql](frames.sql). Mỗi hàng ứng với một tiến trình Mochy. Nếu app khởi động lại hoặc không có hàng nào, kiểm tra bản ghi và đo lại. Truy vấn lấy thời lượng dài nhất của các lớp cùng mã khung trong một tiến trình, tính p50 và p95 theo thứ hạng làm tròn lên. Khung trễ là `Late Present` trên tổng khung đã hiển thị có thời lượng hợp lệ. Khung bị bỏ, chưa hoàn tất hoặc thiếu loại hiển thị không nằm trong mẫu. Không suy ra thời gian khung từ video.

| Commit và ZIP | Máy và bản app | Thao tác | p50 (ms) | p95 (ms) | Trễ / tổng | Bằng chứng |
|---|---|---|---:|---:|---:|---|
| 0cd0db2 · 2.8.0 | Gốc | Tab, cuộn, trình phát | — | — | — | Chưa đo |
| 0cd0db2 · 2.8.0 | Đã vá | Tab, cuộn, trình phát | — | — | — | Chưa đo |

Khi có số liệu, tách từng thao tác thành một dòng và thêm các dòng cho bản tích hợp cùng máy. Lưu bản ghi ở nơi riêng vì có thể chứa tên ứng dụng khác.

## Chuẩn bị bản phát hành

Trên bản ghép của nhóm, chạy `python3 -B tools/qa.py` để dựng ZIP thử trong `dist/` và kiểm tra lại. Khi người phụ trách #2 đã tăng phiên bản trong manifest, dùng tệp này cho các phép thử cài đặt và đo trên máy. Sau khi xác nhận kết quả, chạy `python3 -B tools/qa.py --release`. Lệnh kiểm tra lại toàn bộ, chỉ lưu phiên bản cao hơn tất cả gói hiện có và từ chối ghi đè. Đối chiếu SHA-256 với ZIP đã đo trước khi đưa tệp mới vào PR.
