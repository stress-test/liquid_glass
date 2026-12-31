# Tích hợp kính khi kéo trình phát

Bản vá thử nghiệm thay đổi sáu tệp Kotlin của [Mochy Music ở commit 079c5e5](https://github.com/realidkroo/Mochy-Music/commit/079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75). Mục tiêu là giữ lớp chụp nền lâu hơn, đưa tiến độ kéo vào shader và chuyển dần sang nền trình phát. Bản ZIP vẫn hoạt động độc lập trên Mochy gốc.

## Chuẩn bị

Cần JDK 21, Android SDK theo yêu cầu của dự án Mochy và Git. Từ thư mục gốc Liquid-glass, dùng một thư mục mới bên cạnh dự án.

```bash
git clone https://github.com/realidkroo/Mochy-Music.git ../Mochy-Music
git -C ../Mochy-Music switch -c liquid-sheet 079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75
git -C ../Mochy-Music apply --check "$PWD/android/liquid-sheet.patch"
git -C ../Mochy-Music apply "$PWD/android/liquid-sheet.patch"
(cd ../Mochy-Music && ./gradlew :app:assembleArm64FossDebug --no-configuration-cache)
```

Nếu đã có bản sao Mochy riêng, kiểm tra `git status` và đúng commit trước khi áp dụng. Dừng nếu kiểm tra bản vá thất bại.

## Kiểm tra

Cài bản debug trên máy thử. Chọn Liquid glass cho cả trình phát và thanh dưới, bật blur và đặt Drag refraction lớn hơn 0. So sánh với Drag refraction bằng 0. Thử cả hai chiều, giữ giữa hành trình rồi đảo chiều, chuyển sang lời bài hát, đổi bài và đổi giao diện. Báo cáo riêng kết quả trên app gốc và app đã vá.

## Cập nhật bản vá

Giữ thay đổi trong nhánh riêng của bản sao Mochy. Kiểm tra danh sách tệp trước khi xuất lại.

```bash
git -C ../Mochy-Music diff --stat 079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75 -- app/src/main/kotlin
git -C ../Mochy-Music diff 079c5e5d62fab52bf21e2bcc5acfa12a40e1fb75 -- app/src/main/kotlin > android/liquid-sheet.patch
git -C ../Mochy-Music apply --reverse --check "$PWD/android/liquid-sheet.patch"
```

Chỉ commit tệp vá, hướng dẫn và kết quả kiểm thử vào nhánh `feat/android-drag` của Liquid-glass. Không chép mã nguồn app hoặc tệp ký vào module.
