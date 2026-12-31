# 4/5 · Tích hợp kính theo hành trình kéo trên Android

**Nhánh** `feat/android-drag`  
**Phạm vi** `android/`

Xử lý giới hạn che nền ở khoảng 18% hành trình mở trình phát trong Mochy gốc. Đây là thay đổi mã Android riêng.

## Tiêu chí hoàn thành

- [ ] Áp dụng bản vá lên đúng commit Mochy theo android/README.md rồi build APK debug cho ARM64. Sửa lỗi biên dịch nếu có.
- [ ] So sánh app gốc và app có bản vá ở các mốc 0%, 18%, 50%, 80%, 100%. Thử dừng, đảo chiều và thả nhanh.
- [ ] Kiểm tra Drag refraction bằng 0, đổi module và mở lời bài hát. Ghi phiên bản máy và kết quả build.

## Kiểm tra

Chạy trên bản sao Mochy chưa áp dụng bản vá. Xem [hướng dẫn Android](../android/README.md).

```bash
git -C ../Mochy-Music apply --check "$PWD/android/liquid-sheet.patch"
```

Bản vá dùng ID `liquid_glass` và giá trị `sheetBend` lớn hơn 0. Không đưa APK, khoá ký hoặc toàn bộ mã nguồn Mochy vào ZIP module.

Tạo một pull request vào `main` và đính kèm kết quả kiểm tra, các bước tái hiện hoặc ảnh trước và sau. Ghi rõ phần chưa thử.
