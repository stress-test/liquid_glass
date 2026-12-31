# Liquid glass 2.8.2 cho Mochy Music gốc

[Liquid-glass-2.8.2-stock.mochyymodule.zip](../releases/qa/Liquid-glass-2.8.2-stock.mochyymodule.zip) · Bản thử cho Android 13 trở lên.

Trong Mochy Music, chọn **Settings → Module Manager → Add modules → Add from a file**. Chọn nguyên ZIP và bật **Liquid glass** nếu ứng dụng yêu cầu. Gói cài mới mặc định dùng **Cover → Card** và **Drag refraction → 1**. Nếu đã dùng bản cũ, Mochy có thể giữ lại cài đặt trước đó. Giữ nguyên ID `liquid_glass`.

## Hiệu ứng khi kéo

Mochy gốc [che kín nền trang khi mở đến 18%](https://github.com/realidkroo/Mochy-Music/blob/079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75/app/src/main/kotlin/com/mochyy/mochymusic/ui/player/MorphingCover.kt#L2279-L2289). Vùng đã bị che không còn trong ảnh mà [shader toàn màn hình](https://github.com/realidkroo/Mochy-Music/blob/079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75/app/src/main/kotlin/com/mochyy/mochymusic/ui/component/LookEffects.kt#L35-L45) nhận được.

- Khi bắt đầu kéo, kính mini của Mochy lấy hình từ trang đang mở. Bìa chuyển động theo cơ chế `open: morph` của ứng dụng.
- Hai vệt sáng trên mép trên giúp shader xác định vị trí trình phát từng khung hình. Viền rộng tối đa khoảng 25 dp khúc xạ phần trang còn thấy sát phía trên. Khi hết khoảng trống, ánh sáng lấy từ bên trong trình phát. Hiệu ứng theo vị trí, không chạy theo đồng hồ hay thời lượng bài hát.
- Nếu vệt sáng bị che, ví dụ khi dùng bìa tràn màn hình, shader bỏ qua các hàng ảnh không nhận diện được. Đặt **Drag refraction** bằng 0 để tắt khúc xạ mới. Trên Android dưới 13, Mochy không chạy shader toàn màn hình.

## Kiểm tra lại

Trong môi trường đã cài phụ thuộc của dự án, chạy từ thư mục gốc của nhánh `test/qa`.

```bash
python3 -B tools/check_stock.py
```

Lệnh kiểm tra SHA-256 của bản QA 2.8.1, dựng lại bản 2.8.2 trong thư mục tạm từ gói đó và [ba shader](../releases/qa/stock-2.8.2/), so sánh từng byte với ZIP rồi kiểm tra GLES và mô phỏng kéo bằng Skia. Gói chỉ có manifest, ảnh PNG và mã shader. Mã nguồn ứng dụng và gói 2.8.0 giữ nguyên.

SHA-256 của gói 2.8.2 là `eff349f353790b8387b58d1458512aeac35d1d43c9d220ab9e8ab0526942fde6`.

- Dùng trình đọc manifest, bộ kiểm tra shader và bộ phân tích giao diện của Mochy Music 10.6.7 build #1328 trên JVM. Nhận 22 trang, 50 cài đặt, 8 biến thể và các giá trị Drag refraction 0, 0.35, 1.
- Thử với Skia và Mesa trên Linux, 18 vị trí theo cả hai chiều ở mật độ 1, 2, 2.75 và 3.5. Kiểm tra đổi màu trang phía trên ở 18%, 50%, 80%, 93%, giữ, đảo chiều, dịch chuyển lẻ pixel, lớp tối và tắt hiệu ứng. Kiểm tra các vùng ngoài viền và trang không có trình phát.
- Chưa thử nhập trên điện thoại hay đo FPS. Shader toàn màn hình cần thêm một lượt vẽ. Trên máy thật, cần thử kéo chậm, dừng giữa chừng, đảo chiều, thu gọn tab, mở lời bài hát và so sánh độ mượt khi bật hoặc tắt khúc xạ.
