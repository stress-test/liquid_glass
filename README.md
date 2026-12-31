<div align="center">

# ◈ Liquid Glass

**Một lớp kính sống cho Mochy Music.**

Khúc xạ theo nội dung · Ánh sáng mềm · Trình phát giàu chiều sâu

![Version](https://img.shields.io/badge/module-2.8.0-64748b?style=flat-square)
![Platform](https://img.shields.io/badge/platform-Android-3DDC84?style=flat-square)
![Shaders](https://img.shields.io/badge/rendering-AGSL-8b5cf6?style=flat-square)
[![Issues](https://img.shields.io/github/issues/stress-test/liquid_glass?style=flat-square)](https://github.com/stress-test/liquid_glass/issues)

[**↓ Tải module 2.8.0**](https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip) · [Android](android/README.md) · [Roadmap](#phân-công-cho-5-người) · [Pull requests](https://github.com/stress-test/liquid_glass/pulls)

</div>

---

## Tổng quan

Liquid Glass là module giao diện cho Mochy Music, kết hợp nền đen với hiệu ứng quang học trên thanh điều hướng, ảnh bìa và trình phát.

| Thành phần | Trải nghiệm |
| :--- | :--- |
| **Navigation** | Thanh điều hướng khúc xạ nội dung phía sau |
| **Player** | Kính trên ảnh bìa và ánh sáng ở viền |
| **Live Glass** | Nền chuyển động trong trình phát |
| **Optics** | Tùy chỉnh Lens curvature, Edge depth và Drag refraction |

> [!NOTE]
> Phiên bản module hiện được cung cấp là **2.8.0**. Các nâng cấp trên nhánh phát triển chưa mặc nhiên thuộc bản phát hành này.

## Cài đặt nhanh

1. [Tải tệp module ZIP](https://github.com/stress-test/liquid_glass/raw/refs/heads/main/releases/Liquid-glass-2.8.0.mochyymodule.zip).
2. Trong Mochy, mở **Settings → Module Manager → Add modules → Add from a file**.
3. Chọn tệp `.mochyymodule.zip` trực tiếp, không giải nén.
4. Mở **Mochy → Liquid glass** để tùy chỉnh hoặc bật **Live Glass**.

## Cấu trúc dự án

| Thư mục | Vai trò |
| :--- | :--- |
| [src/](src/) | Mã nguồn module và shader |
| [android/](android/) | Tích hợp Android thử nghiệm |
| [tests/](tests/) | Kiểm thử đồ họa và thiết bị |
| [tools/](tools/) | Công cụ build và đóng gói |
| [releases/](releases/) | Gói module đã phát hành |
| [team/](team/) | Phân công và tiêu chí nghiệm thu |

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

## Bắt đầu làm việc

Ví dụ cho người 1 trên bản clone mới, thay tên nhánh theo bảng khi nhận nhiệm vụ khác.

```bash
git clone https://github.com/stress-test/liquid_glass.git
cd liquid_glass
git switch feat/optics
python3 tools/build.py
```

Dùng Python 3.10 trở lên. Mã nguồn module nằm trong `src/`. Lệnh build kiểm tra tệp tham chiếu, cài đặt, định danh, định dạng và CRC rồi tạo ZIP ở `dist/`. Chỉ thư mục nguồn module được đưa vào gói. Gói cài đặt trong `releases/` giữ nguyên bản đã phát hành.

Sau khi sửa và chạy kiểm thử, người 1 có thể đẩy thay đổi bằng các lệnh sau. Các thành viên khác thay đường dẫn và mô tả cho đúng nhiệm vụ.

```bash
git add src/shaders/liquid_glass.agsl
git commit -m "Giảm rung ở mép kính khi cuộn"
git push -u origin HEAD
```

Mở pull request vào `main`, liên kết Issue và ghi kết quả thử. Chỉ đưa các tệp thuộc nhiệm vụ vào PR. Nếu cần thay đổi giao diện dùng chung, ghi rõ trong Issue để người phụ trách tệp đó cập nhật.

## Kiểm tra đồ họa

Bộ kiểm tra dùng Python 3.12, Skia và Mesa trên Linux. Môi trường cần thư viện EGL và GLES 3.0. Trên Ubuntu có thể cài `libegl1`, `libegl-mesa0`, `libgles2` và `libgl1-mesa-dri`.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python tools/build.py
python tests/render.py
python tests/motion.py
python tests/gles.py
```

- `render.py` kiểm tra cấu trúc gói, nút phát và 240 cấu hình shader.
- `motion.py` kiểm tra ảnh nền thay đổi, khúc xạ màu và kéo tab qua lại ở 41 vị trí.
- `gles.py` thử biên dịch và liên kết shader qua chuyển đổi GLES 3.0 mô phỏng.

Các phép thử trên máy tính chưa đo được hiệu năng của điện thoại. Ghi kết quả máy thật vào [bảng kiểm](tests/devices.md).

## Giới hạn và nguồn

Mochy gốc che nền trang khi mở khoảng 18% hành trình trình phát. Khi đó module tiếp tục lấy màu từ ảnh bìa và nền trình phát. [Bản vá Android thử nghiệm](android/README.md) dành riêng cho việc kéo dài hiệu ứng này. Bản vá đã được kiểm tra khả năng áp dụng lên mã nguồn gốc, chưa được build hay thử trên máy thật.

Giao diện phát triển từ module Pearmochy do chủ dự án cung cấp. Dự án sử dụng định dạng module của [Mochy Music](https://github.com/realidkroo/Mochy-Music). Thông tin về dự án gốc và quyền sử dụng tài nguyên cần được giữ lại khi chia sẻ bản chỉnh sửa.

---

<div align="center">

**Liquid Glass · Built for Mochy Music**

[Issues](https://github.com/stress-test/liquid_glass/issues) · [Contribute](https://github.com/stress-test/liquid_glass/pulls) · [Upstream](https://github.com/realidkroo/Mochy-Music)

</div>
