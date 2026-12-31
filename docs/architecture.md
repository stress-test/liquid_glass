# Kiến trúc

Liquid Glass là module giao diện dựa trên cấu hình của Mochy Music và các shader AGSL, không phải một trình phát nhạc độc lập.

| Lớp | Vai trò |
| --- | --- |
| `src/manifest.json` | Định nghĩa bố cục, trạng thái, liên kết uniform và tùy chỉnh |
| `src/shaders/` | Hiệu ứng khúc xạ, ảnh bìa, điều hướng và nền |
| `src/images/` | Tài nguyên ảnh của module |
| `tools/build.py` | Kiểm tra đầu vào và đóng gói ZIP |
| `tests/` | Kiểm thử cấu trúc, Skia, chuyển động và GLES |
| `android/` | Bản vá tích hợp Android thử nghiệm, độc lập với đóng gói module |

## Luồng phát triển

```mermaid
flowchart LR
  A[Manifest + shader] --> B[Build ZIP]
  B --> C[Render checks]
  B --> D[Motion checks]
  A --> E[GLES compile]
  C --> F[Device QA]
  D --> F
  E --> F
  F --> G[Release review]
```

Kiểm thử mô phỏng không thay thế phép đo GPU hoặc FPS trên Android. Hãy dùng [bảng kiểm máy thật](../tests/devices.md).
