# Đóng góp cho Liquid Glass

Cảm ơn bạn đã tham gia phát triển Liquid Glass. Dự án sử dụng các nhánh theo nhiệm vụ để giảm xung đột.

## Bắt đầu

- Xem [phân công hiện tại](README.md#phân-công-cho-5-người) và [Issues](https://github.com/stress-test/liquid_glass/issues).
- Clone repo, chuyển sang nhánh phụ trách; nếu không có quyền ghi, dùng fork.
- Chỉ chỉnh sửa các tệp trong phạm vi nhiệm vụ; phối hợp với người 2 trước khi đổi manifest hoặc uniform dùng chung.
- Không thay thế gói phát hành trong `releases/` bằng bản thử nghiệm.

## Kiểm tra trước khi mở PR

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python tools/build.py
python tests/render.py
python tests/motion.py
python tests/gles.py
```

Môi trường đồ họa Linux cần Skia, Mesa, EGL và GLES 3.0. Xem [README](README.md#kiểm-tra-đồ-họa).

## Review

Mở PR vào `main` và liên kết Issue. Nêu phạm vi, cách tái hiện, kết quả thực tế và phần chưa kiểm thử. Thay đổi UI nên có ảnh hoặc video trước/sau. Không tuyên bố hiệu năng máy thật dựa trên mô phỏng; dùng [bảng kiểm thiết bị](tests/devices.md).

Giữ nguyên ghi công và quyền sử dụng tài nguyên gốc.
