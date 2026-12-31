# 2/5 · Làm mượt thao tác kéo tab và thu gọn thanh dưới

**Nhánh** `feat/navigation`  
**Phạm vi** `src/shaders/scroll.agsl`, `src/manifest.json`

Làm cho vệt sáng đi theo chuyển động khi kéo tab, cuộn danh sách và thu gọn thanh dưới.

## Tiêu chí hoàn thành

- [ ] Kiểm tra rê ngang qua cả 5 tab, thả giữa hai tab và đổi hướng trước khi thả.
- [ ] Thử cuộn lên, xuống khi đang phát nhạc. Thanh dưới phải gập và mở không đè nút tìm kiếm.
- [ ] Mở Home, New, Mochy, Library và Search. Kiểm tra nền đen và đường dẫn cài đặt Liquid glass.

## Kiểm tra

Chuẩn bị môi trường như [README](../README.md), sau đó chạy từ thư mục gốc.

```bash
python3 tools/build.py
python3 tests/render.py
```

Phụ trách các phần `bar`, `mini`, `pages` và tích hợp thay đổi cài đặt trong manifest. Giữ `open=morph` và đường dẫn shader ổn định.

Tạo một pull request vào `main` và đính kèm kết quả kiểm tra, các bước tái hiện hoặc ảnh trước và sau. Ghi rõ phần chưa thử.
