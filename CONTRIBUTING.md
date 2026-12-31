[Liquid Glass](README.md) / Đóng góp

# Đóng góp cho Liquid Glass

Mỗi [nhiệm vụ](README.md#phân-công-cho-5-người) có nhánh, tệp phụ trách và tiêu chí nghiệm thu riêng. Mở đúng Issue trước khi bắt đầu. Nếu chưa có quyền ghi, hãy tạo fork và gửi pull request từ fork.

## Chuẩn bị

```bash
git clone https://github.com/stress-test/liquid_glass.git
cd liquid_glass
git branch --remotes
```

Chuyển sang nhánh ghi trong bảng phân công bằng `git switch`. Với fork, dùng địa chỉ bản fork khi clone. Trước khi đổi manifest hoặc uniform dùng chung, phối hợp với người 2 và nêu rõ tham số bị ảnh hưởng.

- [Mã module](src/) gồm manifest, shader và biểu tượng. [Sơ đồ kiến trúc](docs/architecture.md) mô tả dữ liệu đi từ Mochy tới mỗi khung hình.
- [Bản vá Android](android/README.md) áp dụng trên bản sao Mochy riêng. Giữ mã ứng dụng và tệp ký ngoài repository này.
- [Gói phát hành](releases/) do người 5 phụ trách. Khi kiểm thử, dùng tệp trong `dist/`.

## Kiểm tra trước khi mở PR

Mở mục [Đóng gói và kiểm tra đồ họa trên Linux](README.md#kiểm-tra-đồ-họa) để cài môi trường. Chạy từ thư mục gốc với môi trường ảo đã kích hoạt. Chạy build trước các kiểm thử đọc tệp ZIP.

| Lệnh | Nội dung kiểm tra |
| --- | --- |
| `python tools/build.py` | Định danh, cấu hình, tài nguyên, CRC và nội dung gói |
| `python tests/render.py` | Nút phát, ảnh bìa và 240 cấu hình kết xuất |
| `python tests/motion.py` | Nền thay đổi, khúc xạ màu và hành trình kéo qua lại ở 41 vị trí |
| `python tests/gles.py` | Biên dịch và liên kết các shader với GLES 3.0 |

Đối với thay đổi giao diện, dùng cùng một ảnh bìa và thao tác cho cả hai lần ghi hình. Nêu rõ nguồn ảnh là bản dựng Skia hay điện thoại. Đo FPS và độ trễ theo [bảng kiểm thiết bị](tests/devices.md).

Đối với tài liệu, kiểm tra liên kết tải, hình minh họa, văn bản thay thế, chế độ sáng và tối. Thử chiều rộng 320 px và bật tùy chọn giảm chuyển động. Khi đổi ảnh động, cập nhật cả ảnh tĩnh.

Để kiểm tra các đường dẫn nội bộ và đối chiếu mã SHA-256 của gói trong hướng dẫn, chạy thêm hai lệnh sau.

```bash
python -m pip install 'markdown-it-py>=4,<5'
python .github/scripts/check_docs.py
```

## Gửi thay đổi

1. Soát `git diff --check` và `git status --short`. Loại tệp sinh ra trong quá trình thử khỏi thay đổi.
2. Mở [pull request](https://github.com/stress-test/liquid_glass/compare) vào `main`. Liên kết Issue và ghi kết quả từng bài đã chạy. Nêu lý do với phần chưa thử.
3. Theo dõi [Module CI](https://github.com/stress-test/liquid_glass/actions/workflows/ci.yml). Sau khi thành công, mở mục **Artifacts** trong lượt chạy để tải ZIP thử nghiệm và `SHA256SUMS.txt`. Gói thử được lưu 14 ngày.

Giữ thông tin ghi công Pearmochy, Mochy Music và các điều kiện sử dụng tài nguyên gốc.
