[Liquid Glass](README.md) / Lịch sử phiên bản

# Lịch sử phiên bản

## Thay đổi trên repository

- README có banner mới, hoạt ảnh điều hướng và ảnh so sánh các mức khúc xạ. Trình duyệt ưu tiên giảm chuyển động có thể dùng ảnh tĩnh.
- [Hướng dẫn sử dụng](docs/guide.md) bổ sung ba cấu hình kính, cách xử lý lỗi thường gặp và mã kiểm tra của gói 2.8.0.
- [Tài liệu kỹ thuật](docs/architecture.md) mô tả đường đi của dữ liệu từ Mochy tới shader và cách dựng các cảnh thử.
- [Module CI](https://github.com/stress-test/liquid_glass/actions/workflows/ci.yml) kiểm tra đường dẫn tài liệu, đối chiếu mã gói phát hành rồi chạy đóng gói, kết xuất, chuyển động và GLES. Mỗi lượt thành công có gói thử nghiệm kèm mã SHA-256.
- [Quy trình đóng góp](CONTRIBUTING.md) và [mẫu báo lỗi, đề xuất](https://github.com/stress-test/liquid_glass/issues/new/choose) tách kết quả mô phỏng khỏi kết quả thử trên thiết bị.

## 2.8.0

[**Tải module 2.8.0**](https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip) · [Hướng dẫn cài đặt](docs/guide.md#cài-vào-mochy) · [SHA-256](docs/guide.md#kiểm-tra-gói-tải-về)

Bản phát hành này có nền đen, thanh điều hướng khúc xạ theo nội dung, hiệu ứng kính trên ảnh bìa và chế độ Live Glass. Người dùng có thể chỉnh độ cong thấu kính, độ sâu ở mép và mức khúc xạ khi kéo.

Các thay đổi đang thử nghiệm trong [pull request](https://github.com/stress-test/liquid_glass/pulls) và [bản vá Android](android/README.md) nằm ngoài gói ZIP này.
