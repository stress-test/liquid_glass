# Kính theo hành trình kéo trình phát

Bản vá dành cho [Mochy Music của realidkroo, commit 079c5e5](https://github.com/realidkroo/Mochy-Music/commit/079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75). ZIP Liquid glass vẫn cài được độc lập trên Mochy gốc.

Khi dùng Liquid glass cho cả trình phát và thanh dưới, bật blur và đặt **Drag refraction** lớn hơn 0, trình phát truyền tiến độ kéo cho shader qua `morph`. Viền và vùng cắt dùng chung bán kính. Lớp nền đen bắt đầu hiện sau 80%, che kín ở 97%. Khi đó app dừng chụp nền và tháo lớp kính. Kéo ngược qua mốc này sẽ bật lại cả hai. Trình phát dùng cử chỉ của trang chứa nó để tránh tự đóng khi người dùng đang giữ.

Chỉ kích hoạt khi Android 13 trở lên có shader gốc và đã chụp được nền, trình phát đang dùng kiểu module có `open=morph`, thanh dưới và trình phát cùng nguồn và `sheetBend > 0`. ID của manifest là `liquid_glass`. Khi chọn **Add from a file**, `LocalModule.idFor` đổi ID lúc chạy thành `local.liquid_glass`. Bản vá cũ chỉ so sánh ID gốc nên không bật được khi nhập ZIP. Bản vá này nhận cả hai dạng, với điều kiện hai ID lúc chạy trùng khớp. Khi đổi trình phát, tắt blur, đặt thanh trượt về 0 hoặc mất nền, app dùng lại cơ chế của Mochy. Thay đổi nằm trong bảy tệp Kotlin và một tệp kiểm thử đi kèm bản vá.

## Dựng hai bản để đối chiếu

Nếu chỉ muốn cài giao diện, mở **Settings → Module Manager → Add modules → Add from a file** và chọn nguyên ZIP. Các bước dưới đây chỉ dùng để kiểm tra phần kéo trong mã Android.

Dùng JDK 21, SDK Platform 37, Build Tools 36.0.0, NDK 27.0.12077973 và CMake 3.22.1. Từ gốc Liquid glass, dùng hai thư mục mới cho Mochy. Giữ nguyên thông tin tác giả và giấy phép của dự án gốc.

```bash
set -e
base=079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75
git clone https://github.com/realidkroo/Mochy-Music.git ../Mochy-Music
git -C ../Mochy-Music switch -c liquid-sheet "$base"
git -C ../Mochy-Music worktree add --detach ../Mochy-stock "$base"
patch="$PWD/android/liquid-sheet.patch"
test "$(git -C ../Mochy-Music rev-parse HEAD)" = "$base"
test -z "$(git -C ../Mochy-Music status --porcelain)"
git -C ../Mochy-Music apply --check --whitespace=error "$patch"
git -C ../Mochy-Music apply "$patch"
git -C ../Mochy-Music apply --reverse --check "$patch"
(cd ../Mochy-Music && ./gradlew :app:compileArm64FossDebugKotlin :app:assembleArm64FossDebug --no-configuration-cache)
(cd ../Mochy-Music && ./gradlew :app:testArm64FossDebugUnitTest --tests '*LiquidSheetTest' --no-configuration-cache)
(cd ../Mochy-stock && ./gradlew :app:assembleArm64FossDebug --no-configuration-cache)
```

Hai bản dùng cùng ID debug. Dùng cùng máy và cùng khóa debug để cài lần lượt. Ghi rõ bản đang chạy. Không cài đè lên bản cá nhân nếu cần giữ dữ liệu. Tìm APK trong `app/build/outputs/apk/` của từng thư mục.

## So sánh năm mốc

Bảng dưới ghi **alpha của nền trình phát** theo mã nguồn gốc (`sheetBackdropAlpha`) và hàm Kotlin đã chạy trên JVM (`LiquidSheet.ground`). Cột nền đen là lớp riêng phía sau trình phát. Đây là giá trị đầu vào của các lớp, không phải độ trong suốt đo từ ảnh chụp màn hình.

| Độ mở | Mochy gốc | Đã vá | Nền đen đã vá | Chụp nền theo ngưỡng gốc / đã vá |
|---|---:|---:|---:|---|
| 0% | 0 | 0 | 0 | Bật / bật |
| 18% | 1 | 0,0205 | 0 | Bật / bật |
| 50% | 1 | 0,1200 | 0 | Bật / bật |
| 80% | 1 | 0,6219 | 0 | Dừng / bật |
| 100% | 1 | 1 | 1 | Dừng / dừng |

### Thử trên điện thoại

1. Cài cùng ZIP 2.8.0 và mở cùng danh sách nhiều màu. Bật blur, chọn Liquid glass cho cả hai vị trí và đặt Drag refraction bằng 1. Ghi máy, Android, tần số quét, phiên bản app, bản vá và chất lượng blur.
2. Kéo từ mini player lên lần lượt qua năm mốc trong bảng, giữ một giây ở mỗi mốc rồi kéo ngược. Quan sát ảnh bìa, viền và nền trang. Thử riêng 18% → 50% → 18%, sau đó thả nhanh theo hai chiều. Kiểm tra nền khi kéo xuống từ 100% qua 97%.
3. Đặt Drag refraction về 0 và thử lại. Bật lại, tắt blur, đổi trình phát trong khi giữ thanh dưới Liquid glass, rồi đổi cả module. Kiểm tra hiệu ứng cũ biến mất và cử chỉ đóng hoạt động.
4. Mở lời bài hát và hàng đợi, cuộn, bấm quay lại, đổi bài và kéo xuống. Ghi thao tác nào đóng sai lớp, gây nháy hoặc làm mất ảnh bìa. Lặp lại với bản app còn lại và điền [bảng thiết bị](../tests/devices.md).

## Kết quả ngày 31/12/2026

- Đã kiểm tra áp dụng trên cây nguồn sạch và kiểm tra đảo ngược ở đúng commit. Bốn kiểm thử JUnit 4.13.2 chạy trực tiếp trên JVM đều đạt. Phạm vi gồm tiền tố khi nhập ZIP, ID và giá trị thanh trượt, ngưỡng chụp, bán kính, độ mờ, giữ, đảo chiều và nhảy mốc.
- **Build thành công** trên Linux x86-64 với Temurin 21.0.7, Gradle 9.3.1, SDK 37 và Build Tools 36.0.0. Đã chạy `:app:compileArm64FossDebugKotlin` và `:app:assembleArm64FossDebug` cùng lúc với `--no-configuration-cache --no-parallel --max-workers=1 --no-daemon -Pkotlin.compiler.execution.strategy=in-process`. Dùng heap 6656 MiB và G1GC để hạn chế bộ nhớ. AGP 9.0.0 cảnh báo chỉ được kiểm thử đến SDK 36.1.
- Mochy 10.6.7 build #1328, `com.mochy.mochymusic.debug`, chỉ có `arm64-v8a`. Đã kiểm tra chữ ký debug v2, căn chỉnh ZIP, CRC và chuỗi `local.liquid_glass` trong DEX. Chạy lại bốn kiểm thử JVM với lớp LiquidSheet do Gradle biên dịch đều đạt. Không đưa APK hoặc khóa vào repo.
- Đã đọc ZIP 2.8.0 gốc và [ZIP thử 2.8.1 từ PR #9](https://github.com/stress-test/liquid_glass/pull/9) bằng `WebModuleManifest.parse` và `LocalModule` của Mochy trên JVM. Cả hai có cùng ID `local.liquid_glass`, 22 trang, 50 cài đặt, thanh dưới, trình phát morph và shader `shaders/liquid_glass.agsl`. Đổi `sheetBend` từ 1 về 0 cho đúng hai giá trị ở đầu vào shader.
- Chưa có điện thoại trong danh sách `adb devices -l`. Chưa kiểm tra cử chỉ thật, lời bài hát, đổi module, cài đặt và tốc độ khung hình trên Android.

## Xuất lại bản vá

Nếu tạo lại từ bản sao Mochy đã chỉnh sửa, đưa cả hai tệp mới vào bản diff. Kiểm tra phạm vi trước khi xuất.

```bash
git -C ../Mochy-Music add -N app/src/main/kotlin/com/mochyy/mochymusic/ui/component/LiquidSheet.kt app/src/test/kotlin/com/mochyy/mochymusic/ui/component/LiquidSheetTest.kt
git -C ../Mochy-Music diff --stat "$base" -- app/src/main/kotlin app/src/test/kotlin
git -C ../Mochy-Music diff "$base" -- app/src/main/kotlin app/src/test/kotlin > android/liquid-sheet.patch
git -C ../Mochy-stock apply --check "$PWD/android/liquid-sheet.patch"
git -C ../Mochy-Music apply --reverse --check "$PWD/android/liquid-sheet.patch"
```

Chỉ đưa bản vá và hướng dẫn kèm kết quả vào nhánh `feat/android-drag`. Giữ APK, mã nguồn Mochy và khóa ký ngoài ZIP module.
