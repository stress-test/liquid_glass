# 1/5 · Tối ưu khúc xạ ở mép kính

**Nhánh** `feat/optics`  
**Phạm vi** `src/shaders/liquid_glass.agsl`

Giảm rung và răng cưa ở vùng khúc xạ khi nền có chữ nhỏ hoặc chuyển nhanh.

## Tiêu chí hoàn thành

- [ ] So sánh độ cong ở mức 0%, 50% và 100% trên nền kẻ ô, ảnh bìa và chữ nhỏ.
- [ ] Giữ màu phản chiếu ở viền đối diện, tránh làm mờ tâm nút tròn hoặc tạo vệt cắt góc.
- [ ] Kiểm tra cả hai mức chất lượng. Ghi số lần lấy mẫu và so sánh khung hình trước, sau.

## Kiểm tra

Chuẩn bị môi trường như [README](../README.md), sau đó chạy từ thư mục gốc.

```bash
python3 tools/build.py
python3 tests/motion.py
```

Giữ tên và đơn vị của các uniform, nhất là `sheetBend`, `curvature` và `edgeDepth`. Thống nhất với người 2 nếu đổi cách đọc `pill`.

Tạo một pull request vào `main` và đính kèm kết quả kiểm tra, các bước tái hiện hoặc ảnh trước và sau. Ghi rõ phần chưa thử.
