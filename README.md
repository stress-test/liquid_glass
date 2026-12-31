<div align="center">

<img src="docs/assets/hero.svg" width="100%" alt="Liquid Glass — Optics. Motion. Clarity." />

# Liquid Glass

**Giao diện kính chuyển động cho Mochy Music.**

[![Module 2.8.0](https://img.shields.io/badge/MODULE-2.8.0-6678b7?style=flat-square)](releases/)
![Android](https://img.shields.io/badge/ANDROID-AGSL-3ddc84?style=flat-square)
[![Module CI](https://github.com/stress-test/liquid_glass/actions/workflows/ci.yml/badge.svg)](https://github.com/stress-test/liquid_glass/actions/workflows/ci.yml)
[![Issues](https://img.shields.io/github/issues/stress-test/liquid_glass?style=flat-square&color=8b9edd)](https://github.com/stress-test/liquid_glass/issues)

<br />

[**Tải Liquid Glass 2.8.0**](https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip) · [Cài đặt](#cài-đặt) · [Kiến trúc](docs/architecture.md) · [Đóng góp](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

</div>

---

## Trải nghiệm

Liquid Glass kết hợp một giao diện nền đen với hiệu ứng khúc xạ và ánh sáng trên thanh điều hướng, ảnh bìa và trình phát. Module được thiết kế để làm việc với hệ thống giao diện của Mochy Music.

<table>
<tr>
<td width="50%">

### Navigation
Khúc xạ nội dung phía sau thanh điều hướng, với cấu hình kéo và thu gọn.

</td>
<td width="50%">

### Player
Kính trên ảnh bìa, ánh sáng viền và cụm điều khiển phát nhạc.

</td>
</tr>
<tr>
<td>

### Live Glass
Nền chuyển động trong trình phát.

</td>
<td>

### Optical controls
Tùy chỉnh Lens curvature, Edge depth và Drag refraction.

</td>
</tr>
</table>

> [!NOTE]
> Banner là hình nhận diện thương hiệu, không phải ảnh chụp ứng dụng. Phiên bản hiện có là **2.8.0**; các cải tiến đang phát triển chưa mặc nhiên nằm trong bản phát hành đó.

## Cài đặt

| Bước | Thao tác |
| :--- | :--- |
| 1 | [Tải module 2.8.0 (.mochyymodule.zip)](https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip) |
| 2 | Mở **Settings → Module Manager → Add modules → Add from a file** trong Mochy |
| 3 | Chọn trực tiếp tệp ZIP, không giải nén |
| 4 | Mở **Mochy → Liquid glass** để tinh chỉnh hoặc bật Live Glass |

Đây là module cho Mochy Music, không phải APK độc lập. Xem [hướng dẫn Android](android/README.md) nếu cần tích hợp bản vá thử nghiệm.

## Dành cho nhà phát triển

```bash
git clone https://github.com/stress-test/liquid_glass.git
cd liquid_glass
python3 tools/build.py
```

Cần Python 3.10+ để đóng gói. Gói đầu ra nằm trong `dist/`. Build xác minh tệp tham chiếu, cài đặt, định danh, định dạng và CRC; không thay đổi các gói đã phát hành trong `releases/`.

| Thành phần | Mô tả |
| :--- | :--- |
| [src/](src/) | Manifest, shader và tài nguyên module |
| [android/](android/) | Tích hợp Android thử nghiệm |
| [tests/](tests/) | Bộ kiểm thử và bảng kiểm thiết bị |
| [tools/](tools/) | Công cụ đóng gói |
| [releases/](releases/) | Gói đã phát hành |
| [team/](team/) | Phạm vi và tiêu chí nghiệm thu |
| [docs/](docs/) | Kiến trúc và nhận diện |

[Xem sơ đồ kiến trúc →](docs/architecture.md)

## Phân công cho 5 người

Mỗi người nhận một [Issue](https://github.com/stress-test/liquid_glass/issues) và làm trên nhánh tương ứng. Bấm tên nhiệm vụ để xem tiêu chí hoàn thành. Nếu chưa có quyền ghi, hãy fork repo và mở pull request từ bản fork.

| Người | Nhiệm vụ | Nhánh | Tệp chính | Issue |
|---|---|---|---|---|
| 1 | [Tối ưu khúc xạ ở mép kính](team/01-optics.md) | [`feat/optics`](https://github.com/stress-test/liquid_glass/tree/feat/optics) | `liquid_glass.agsl` | [#1](https://github.com/stress-test/liquid_glass/issues/1) |
| 2 | [Làm mượt thao tác kéo tab và thu gọn thanh dưới](team/02-navigation.md) | [`feat/navigation`](https://github.com/stress-test/liquid_glass/tree/feat/navigation) | `scroll.agsl`, `manifest.json` | [#2](https://github.com/stress-test/liquid_glass/issues/2) |
| 3 | [Hoàn thiện kính trên ảnh bìa và trình phát](team/03-player.md) | [`feat/player`](https://github.com/stress-test/liquid_glass/tree/feat/player) | `cover.agsl`, `shoulder.agsl`, `dawn.agsl`, `flow.agsl` | [#3](https://github.com/stress-test/liquid_glass/issues/3) |
| 4 | [Tích hợp kính theo hành trình kéo trên Android](team/04-android.md) | [`feat/android-drag`](https://github.com/stress-test/liquid_glass/tree/feat/android-drag) | `android/` | [#4](https://github.com/stress-test/liquid_glass/issues/4) |
| 5 | [Kiểm thử hiệu năng và đóng gói bản phát hành](team/05-qa.md) | [`test/qa`](https://github.com/stress-test/liquid_glass/tree/test/qa) | `tests/`, `tools/`, `releases/` | [#5](https://github.com/stress-test/liquid_glass/issues/5) |

Có thể bắt đầu song song từ cùng bản 2.8.0. Người 5 đo bản gốc trước. Người 2 là đầu mối ghép thay đổi `manifest.json`. Người 4 làm bản vá trên một bản sao Mochy riêng, không chặn việc đóng gói ZIP.

## Quy trình đóng góp

Chuyển sang nhánh tương ứng với nhiệm vụ theo bảng trên, chỉ commit tệp thuộc phạm vi, chạy kiểm thử và mở Pull Request vào `main`. Liên kết Issue, mô tả cách tái hiện và kết quả thực tế.

- [Hướng dẫn đóng góp](CONTRIBUTING.md)
- [Báo lỗi hoặc đề xuất](https://github.com/stress-test/liquid_glass/issues/new/choose)
- [Pull requests](https://github.com/stress-test/liquid_glass/pulls)

## Kiểm tra đồ họa

Bộ kiểm thử dùng Python 3.12, Skia và Mesa trên Linux. Cần EGL và GLES 3.0. Trên Ubuntu:

```bash
sudo apt-get install libegl1 libegl-mesa0 libgles2 libgl1-mesa-dri
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python tools/build.py
python tests/render.py
python tests/motion.py
python tests/gles.py
```

| Kiểm tra | Phạm vi |
| :--- | :--- |
| Build | Cấu trúc gói, tham chiếu, CRC |
| Render | Nút phát và 240 cấu hình shader |
| Motion | Thay đổi nền, khúc xạ màu, kéo tab qua lại ở 41 vị trí |
| GLES | Biên dịch và liên kết shader qua mô phỏng GLES 3.0 |

[GitHub Actions](https://github.com/stress-test/liquid_glass/actions) chứa kết quả CI và gói thử nghiệm khi workflow thành công. Gói CI không tự động trở thành bản phát hành chính thức.

Kết quả mô phỏng không đại diện cho FPS điện thoại. Dùng [bảng kiểm máy thật](tests/devices.md) để nghiệm thu hiệu năng và trải nghiệm.

## Giới hạn và nguồn

Mochy gốc che nền trang khi mở khoảng 18% hành trình trình phát. Khi đó module tiếp tục lấy màu từ ảnh bìa và nền trình phát. [Bản vá Android thử nghiệm](android/README.md) dành riêng cho việc kéo dài hiệu ứng này. Bản vá đã được kiểm tra khả năng áp dụng lên mã nguồn gốc, chưa được build hay thử trên máy thật.

Giao diện phát triển từ module Pearmochy do chủ dự án cung cấp. Dự án sử dụng định dạng module của [Mochy Music](https://github.com/realidkroo/Mochy-Music). Thông tin về dự án gốc và quyền sử dụng tài nguyên cần được giữ lại khi chia sẻ bản chỉnh sửa.


---

<div align="center">

**Liquid Glass** · [Mochy Music](https://github.com/realidkroo/Mochy-Music) · [Changelog](CHANGELOG.md) · [Issues](https://github.com/stress-test/liquid_glass/issues)

</div>
