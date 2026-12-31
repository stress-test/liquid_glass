[Liquid Glass](../README.md) / Kiến trúc

# Từ một khung hình đến lớp kính

Mochy Music cung cấp nội dung phía sau lớp kính và trạng thái tương tác. [Manifest](../src/manifest.json) nối các tùy chọn giao diện với tham số của shader. Khi bạn kéo tab, vùng khúc xạ di chuyển theo vị trí được truyền vào mỗi khung hình.

<img src="assets/navigation-still.webp" width="100%" alt="Kính tập trung ở tab Mochy, với hai mép khúc xạ dải sáng nền">

## Đường đi của dữ liệu

```mermaid
flowchart TD
    M["manifest.json"] --> U["Tùy chọn và uniform"]
    M --> P["Kiểu nền trình phát"]
    P --> B["Nội dung nền trong Mochy"]
    B --> T["Texture sau khi làm mờ"]
    U --> G["liquid_glass.agsl"]
    T --> G
    I["Vị trí tab, nhấn và kéo"] --> G
    G --> V["Thanh điều hướng và nút kính"]
```

### Điều hướng

Trong [liquid_glass.agsl](../src/shaders/liquid_glass.agsl), `pill` xác định vùng chọn, `pillShown` điều khiển mức hiển thị và `pillLift` thay đổi hình dáng khi kéo. `tabRow` mô tả vị trí cùng khoảng cách giữa các tab. [scroll.agsl](../src/shaders/scroll.agsl) xử lý hiệu ứng khi cuộn.

### Tham số quang học

| Điều khiển | Liên kết | Tác dụng |
| --- | --- | --- |
| Refraction | `liquidness` | Cường độ bẻ cong nội dung |
| Lens curvature | `curvature` | Độ cong của thấu kính |
| Edge depth | `edgeDepth` | Độ dịch chuyển ở mép |
| Clarity | `blurBy` → `$clarity` | Thay đổi độ mờ đầu vào trong khoảng 16 đến 0 |
| Dark tint | `tintOpacity` | Mức phủ tối |
| Edge highlights | `glints` | Ánh sáng phản chiếu ở viền |
| Colour dispersion | `splitting` | Độ tách kênh màu |
| Drag refraction | `sheetBend` | Khúc xạ khi kéo trình phát |

**Clarity** tác động trước khi shader nhận ảnh nền. Khi kiểm tra độ trong, giữ nguyên ảnh đầu vào và chỉ thay đổi một tham số mỗi lần. [So sánh ba mức Refraction](guide.md#ba-cấu-hình-kính).

### Trình phát

[Flow](../src/shaders/flow.agsl) và [Dawn](../src/shaders/dawn.agsl) tạo hai nền độc lập. **Live Glass** xếp Dawn, lớp ảnh bìa dịch chuyển và [shoulder.agsl](../src/shaders/shoulder.agsl) theo thứ tự trong `player.variants`. [cover.agsl](../src/shaders/cover.agsl) xử lý riêng phần viền ảnh bìa.

Gói ZIP hoạt động trên Mochy gốc. [Bản vá Android](../android/README.md) thử nghiệm việc truyền tiến độ kéo và giữ nền trang lâu hơn. Bản vá có quy trình build riêng.

## Hình minh họa

Banner là đồ họa nhận diện. Các hình còn lại dùng shader và biểu tượng từ gói **2.8.0**. Skia dựng hiệu ứng, sau đó các biểu tượng, nhãn và khung xem trước được ghép để trình bày trên GitHub. Đây là các cảnh thử, chưa phải ảnh chụp hay kết quả đo trên Android.

| Cảnh | Cách dựng |
| --- | --- |
| [Thanh điều hướng](assets/navigation.webp) | Nền [stage.sksl](../tests/stage.sksl), thanh 350 × 61 dp, `kind=0`, vị trí tab biến thiên từ 0 đến 4. Vòng lặp 120 khung hình trong 5 giây. |
| [Flow và Dawn](assets/player.webp) | Hai nền cùng thời điểm, nút chính 84 dp, nút bên 60 dp, `kind=3`. Hình chỉ lấy vùng điều khiển. |
| [Khúc xạ](assets/refraction.webp) | Nền thử cố định ở `phase=3.56`, `grid=0`. Cùng nút 84 dp, lần lượt đặt `liquidness` bằng 0, 0.5 và 1. |

Có thể kiểm tra riêng từng đầu vào bằng [runtime.py](../tests/runtime.py) và [motion.py](../tests/motion.py). Xem [quy trình kiểm thử](../CONTRIBUTING.md#kiểm-tra-trước-khi-mở-pr) và [bảng đo trên điện thoại](../tests/devices.md).
