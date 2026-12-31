# 3/5 · Hoàn thiện kính trên ảnh bìa và trình phát

**Nhánh** `feat/player`  
**Phạm vi** `src/shaders/cover.agsl`, `src/shaders/shoulder.agsl`, `src/shaders/dawn.agsl`, `src/shaders/flow.agsl`

Làm mượt chuyển tiếp giữa ảnh bìa, ánh sáng ở mép trên và nền sau các nút điều khiển.

## Tiêu chí hoàn thành

- [ ] So sánh ảnh bìa sáng, tối và nhiều chi tiết trên cả Card và Full width.
- [ ] Thử Live Glass khi đổi bài, tạm dừng và phát tiếp. Phần giữa ảnh bìa phải rõ.
- [ ] Quay lại thao tác với ba nút điều khiển ở cả chiều dọc và ngang. Kiểm tra mép kính không nhấp nháy.

## Kiểm tra

Chuẩn bị môi trường như [README](../README.md), sau đó chạy từ thư mục gốc.

```bash
python3 tools/build.py
python3 tests/render.py
```

Giữ nguyên tên tệp và giao diện uniform. Nếu cần đổi cấu hình player, gửi đoạn JSON đề xuất trong PR cho người 2 để ghép vào manifest.

Tạo một pull request vào `main` và đính kèm kết quả kiểm tra, các bước tái hiện hoặc ảnh trước và sau. Ghi rõ phần chưa thử.
