# Báo giá TALIDA tự động

Gõ yêu cầu của khách bằng tiếng Việt (ví dụ `100 thanh C100 dài 4m, màu vân gỗ, 30 cây xương, 10 ty ren`),
công cụ tự nhận sản phẩm, tính m² và đơn giá, rồi xuất **báo giá** và **bảng kê** ra Excel hoặc PDF.
Nút **Xem trước** hiện đúng từng trang A4 sẽ xuất (gộp, chỉ báo giá hoặc chỉ bảng kê) trước khi tải về.

Xương, tắc kê, ty ren, tán được tự thêm theo **định mức từng hệ trần** (SL = m² × a ÷ b, theo bảng định mức công ty 20/12/2026; sửa ở mục *Định mức* trong trang).
Vật tư đã gồm trong giá trần (T-Black, Clip-in, Lay-in có khung, Cell) chỉ in ở bảng kê, không tính tiền.
Ô *Hao hụt vật tư chính (%)* cộng hao hụt vào khối lượng tính tiền ở báo giá; bảng kê giữ diện tích thực.

Toàn bộ chạy trong trình duyệt, không có máy chủ: dữ liệu khách không gửi đi đâu.
Giá sửa trong mục *Bảng giá* được lưu trên trình duyệt đang dùng (dùng *Lưu giá ra tệp* để chuyển sang máy khác).

## Dùng

- Trên mạng: trang GitHub Pages của repo này (mục *About* bên phải).
- Trên máy: chạy `python nguon/build.py`, mở `Bao gia TALIDA.html` bằng Chrome hoặc Edge.

## Cấu trúc

| Tệp | Nội dung |
|---|---|
| `nguon/app.html` | Giao diện, đọc yêu cầu, tính giá, ghi Excel và PDF |
| `nguon/bang_gia.tsv` | Bảng giá (mã, tên, quy cách, độ dày, ĐVT, đơn giá) |
| `nguon/build.py` | Ghép mọi thứ thành một tệp HTML duy nhất |
| `nguon/tai_nguyen.json` | Phông chữ nhúng vào PDF và ảnh tiêu đề công ty |
| `nguon/tai_nguyen.py` | Tạo lại `tai_nguyen.json` (cần `fonttools`, `pillow` và tệp Excel mẫu, không có trong repo) |

Mỗi lần đẩy lên nhánh `main`, GitHub Actions chạy `build.py` và cập nhật trang.

## Phông chữ

PDF nhúng một phần phông Liberation Sans (Copyright 2010 Google Corporation, 2012 Red Hat, Inc.),
phát hành theo [SIL Open Font License 1.1](https://openfontlicense.org).
