<p align="center">
  <img src="docs/assets/liquid-glass.webp" width="100%" alt="Liquid Glass · Giao diện kính cho Mochy Music trên Android">
</p>

<p align="center">
  <a href="https://stress-test.github.io/liquid_glass/"><img src="docs/assets/demo.png" width="135" alt="Thử trực tiếp"></a>&nbsp;&nbsp;<a href="https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip"><img src="docs/assets/download.png" width="138" alt="Tải bản 2.8.0"></a>
</p>

<p align="center">
  <strong>Liquid Glass</strong> biến thanh điều hướng và các nút phát nhạc thành thấu kính.<br>
  Mở <a href="https://stress-test.github.io/liquid_glass/">bản demo</a> để kéo kính trên nền màu hoặc ảnh của bạn.
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/navigation-still.webp">
    <img src="docs/assets/navigation.webp" width="100%" alt="Thấu kính lướt qua năm tab trên thanh điều hướng, làm cong dải sáng xanh và hồng ở bên dưới">
  </picture>
</p>

## Chọn nền cho trình phát

Chọn **Flow** cho những dải sáng xanh tím hoặc **Dawn** cho gam cam ấm. Với **Live Glass**, màu ảnh bìa hòa vào nền mỗi khi đổi bài.

<img src="docs/assets/player.webp" width="100%" alt="So sánh cụm nút lùi, phát và chuyển bài trên nền Flow xanh tím và Dawn cam đỏ">

## Chỉnh độ khúc xạ

Khi tăng **Refraction**, dải hồng uốn sâu hơn vào nút phát và hắt sáng lên mép dưới. Thử **0.50** nếu bạn muốn hiệu ứng nhẹ hơn mức mặc định **1.00**.

<img src="docs/assets/refraction.webp" width="100%" alt="Cùng một nút phát ở ba mức Refraction từ trái sang phải 0.00, 0.50 và 1.00">

[Ba cấu hình kính](docs/guide.md#ba-cấu-hình-kính) · [Xem ảnh tĩnh](docs/assets/navigation-still.webp)

<sub>Banner là hình nhận diện. Các cảnh thử dùng Skia và shader 2.8.0. [Cách dựng hình](docs/architecture.md#hình-minh-họa) · [Kiểm tra trên Android](tests/devices.md)</sub>

## Cài đặt

1. [Tải Liquid Glass 2.8.0](https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip) và giữ nguyên tệp ZIP.
2. Trong **Mochy Music**, mở **Settings → Module Manager → Add modules → Add from a file** rồi chọn tệp vừa tải.
3. Mở **Mochy → Liquid glass** để chọn nền, bật **Glass buttons** và chỉnh độ trong của kính.

[Hướng dẫn](docs/guide.md) · [Khắc phục sự cố](docs/guide.md#khắc-phục-sự-cố) · [Mã SHA-256](docs/guide.md#kiểm-tra-gói-tải-về) · [Phiên bản](CHANGELOG.md)

## Phát triển

[![Module CI](https://github.com/stress-test/liquid_glass/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/stress-test/liquid_glass/actions/workflows/ci.yml)

[Kiến trúc](docs/architecture.md) · [Đóng góp](CONTRIBUTING.md) · [Báo lỗi và đề xuất](https://github.com/stress-test/liquid_glass/issues/new/choose) · [Pull requests](https://github.com/stress-test/liquid_glass/pulls)

<details>
<summary><strong>Phân công và nhánh của 5 thành viên</strong></summary>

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

</details>

<details>
<summary><strong>Đóng gói và kiểm tra đồ họa trên Linux</strong></summary>

## Kiểm tra đồ họa

Cần Python 3.10+ để tạo gói ZIP trong `dist/`. Để chạy đầy đủ các bài kiểm tra như CI, dùng Python 3.12 trên Ubuntu với Mesa, EGL và GLES 3.0.

```bash
git clone https://github.com/stress-test/liquid_glass.git
cd liquid_glass
sudo apt-get update
sudo apt-get install -y python3-venv libegl1 libegl-mesa0 libgles2 libgl1-mesa-dri
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python tools/build.py
python tests/render.py
python tests/motion.py
python tests/gles.py
```

[GitHub Actions](https://github.com/stress-test/liquid_glass/actions) lưu gói thử nghiệm và mã kiểm tra trong 14 ngày. Xem [phạm vi kiểm thử](CONTRIBUTING.md#kiểm-tra-trước-khi-mở-pr) trước khi gửi thay đổi.

</details>

---

Liquid Glass phát triển từ module **Pearmochy** do chủ dự án cung cấp và sử dụng định dạng module của [Mochy Music](https://github.com/realidkroo/Mochy-Music). Khi chia sẻ bản chỉnh sửa, hãy giữ thông tin ghi công và quyền sử dụng tài nguyên gốc.
