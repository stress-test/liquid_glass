[Liquid Glass](../README.md) / Hướng dẫn sử dụng

# Bắt đầu với Liquid Glass

Bạn cần [Mochy Music](https://github.com/realidkroo/Mochy-Music) có **Module Manager** trên Android. Gói ZIP chỉ chứa giao diện, shader và biểu tượng. Bạn có thể dùng trực tiếp trên Mochy gốc.

[**Tải module 2.8.0 · ZIP · 510 KiB**](https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip) · [Cấu hình kính](#ba-cấu-hình-kính) · [Khắc phục sự cố](#khắc-phục-sự-cố)

## Cài vào Mochy

1. Tải tệp `Liquid-glass-2.8.0.mochyymodule.zip` về máy. Giữ nguyên cả tên và phần mở rộng.
2. Mở **Settings → Module Manager → Add modules → Add from a file** trong Mochy. Chọn trực tiếp tệp ZIP.
3. Chọn **Liquid glass** cho trình phát và thanh dưới. Mở **Mochy → Liquid glass** để điều chỉnh.
4. Phát một bài có ảnh bìa, kéo qua lại giữa các tab, sau đó mở trình phát. Bạn sẽ thấy lớp kính đi theo tab được chọn và ba nút điều khiển trên nền trình phát.

## Ba cấu hình kính

<img src="assets/refraction.webp" width="100%" alt="So sánh dải màu đi qua cùng một nút phát khi Refraction tăng từ 0.00 lên 0.50 rồi 1.00">

Ba hình trên chỉ thay đổi **Refraction**. Để thử một trong ba cách phối dưới đây, nhập từng giá trị trong **Liquid glass**. Hai cột đầu là gợi ý chỉnh tay. Cột cuối là mặc định của [bản 2.8.0](../src/manifest.json).

| Thanh chỉnh | Trong nhẹ | Dịu mắt | Mặc định |
| --- | ---: | ---: | ---: |
| Refraction | 0.25 | 0.50 | 1.00 |
| Lens curvature | 0.45 | 0.70 | 1.00 |
| Edge depth | 0.35 | 0.60 | 0.90 |
| Clarity | 1.00 | 0.85 | 0.95 |
| Dark tint | 0.00 | 0.20 | 0.00 |
| Edge highlights | 0.45 | 0.50 | 0.75 |
| Colour dispersion | 0.10 | 0.15 | 0.40 |
| Drag refraction | 0.35 | 0.60 | 1.00 |

**Trong nhẹ** giữ rõ chi tiết nền. **Dịu mắt** làm tối nền sáng để chữ dễ đọc hơn. **Mặc định** cho thấy rõ nhất độ cong ở mép kính. Đổi từng nấc 0.05 và thử lại với cùng một ảnh bìa để dễ so sánh.

## Trình phát

<img src="assets/player.webp" width="100%" alt="Cùng cụm điều khiển trên nền Flow và Dawn">

- **Flow** và **Dawn** nằm trong bộ chọn kiểu bên dưới bản xem trước. Bật **Glass buttons** để thấy màu nền đi qua các nút.
- **Live Glass** kết hợp nền Dawn, một lớp ảnh bìa chuyển động và ánh sáng ở vai trên của trình phát. Thử đổi giữa hai bài có ảnh bìa khác màu.
- Trong **Now Playing → Cover**, chọn **Card** để đặt ảnh trong khung hoặc **Full width** để mở rộng. **Mirrored cover** xuất hiện khi chọn **Full width**.

## Thanh điều hướng

<img src="assets/navigation-still.webp" width="100%" alt="Thanh nổi với năm tab và thấu kính ở tab Mochy">

Trong **Tab bar**, đặt **Style → Floating** và **Material → Glass**. Chọn **Labels → Selected** nếu bạn chỉ muốn hiện tên tab đang mở.

Trong **Tab bar animations**, chọn **When you scroll → Stay** để thanh luôn hiện, hoặc **Fold up** để thu gọn. Để giảm chuyển động, chọn **Nothing** cho **When it's idle** và **When you tap**, rồi tắt **Move with the bass**.

## Khắc phục sự cố

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| Không tìm thấy gói khi cài | Tải lại bằng liên kết ở đầu trang. Nếu bạn đã giải nén, chọn lại tệp ZIP gốc. |
| Thanh dưới biến mất | Kiểm tra **Style** có đang là **Hidden**. Thử **Floating** và **When you scroll → Stay**. |
| Kính quá đục | Tăng **Clarity**, giảm **Dark tint** và kiểm tra **Material → Glass**. |
| Màu loang quanh chữ | Hạ **Colour dispersion**, sau đó giảm **Refraction** nếu mép chữ vẫn khó đọc. |
| Khi kéo trình phát, nền trang biến mất sớm | Mochy gốc che nền trang ở khoảng 18% hành trình. Từ đó hiệu ứng lấy màu từ ảnh bìa và nền trình phát. |

[Bản vá Android thử nghiệm](../android/README.md) kéo dài thời gian giữ nền khi mở trình phát. Bản vá đã được kiểm tra khả năng áp dụng vào mã nguồn gốc. Việc build và thử trên điện thoại vẫn cần được xác nhận riêng.

Nếu lỗi vẫn còn, hãy [gửi báo cáo](https://github.com/stress-test/liquid_glass/issues/new/choose) kèm mẫu máy, phiên bản Android, Mochy, module, kiểu nền và thao tác gây lỗi. Che thông tin cá nhân trong ảnh và nhật ký trước khi gửi.

## Kiểm tra gói tải về

Tệp [ZIP đã phát hành](../releases/Liquid-glass-2.8.0.mochyymodule.zip) có dung lượng **522 506 byte**. Mã SHA-256 dưới đây áp dụng cho tệp này. Bản đóng gói lại trong CI có mã riêng đi kèm.

```text
e82e0ba7ef6c143101923818f543212fe547c9115933d4de0045a2195f9f796b
```

<details>
<summary>Đối chiếu trên máy tính</summary>

Mở terminal tại thư mục chứa tệp đã tải và chạy lệnh phù hợp. So sánh đủ 64 ký tự, bỏ qua khác biệt chữ hoa và chữ thường.

**Windows PowerShell**

```powershell
Get-FileHash -Algorithm SHA256 .\Liquid-glass-2.8.0.mochyymodule.zip
```

**Linux**

```bash
sha256sum Liquid-glass-2.8.0.mochyymodule.zip
```

**macOS**

```bash
shasum -a 256 Liquid-glass-2.8.0.mochyymodule.zip
```

</details>

---

[Trang chính](../README.md) · [Cách dựng hình](architecture.md#hình-minh-họa) · [Lịch sử phiên bản](../CHANGELOG.md)
