# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên: Nguyễn Tuấn Việt**
- **Lớp: CNTT3**
- **Link repository:**
- **Hệ điều hành (Windows/macOS): Windowns**
- **Phiên bản Python (gõ `python --version`): python --3.13.14**

## 4.1. Phân tích độ phức tạp


| Hàm           | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                     |
| -------------- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| tim_khach_tiem | O(n)                                    | Phụ thuộc vào tổng số lượng khách hàng, phải duyệt qua một lần vòng for để tim   |
| loc_trung      | O(n^2)                                  | Sử dụng 2 vòng lặp for lồng nhau, 1 vòng làm đối ttuowngh, vòng 2 làm so sánh check trùng |
| goi_het        | O(n)                                    | Sử dụng 1 vòng for để duyệt hết tất cả danh sách                                               |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [ ]  enqueue
- [ ]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ]  size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ]  huy_tiem
- [ ]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [ ]  hoan_tac đẩy thao tác vào _lam_lai
- [ ]  lam_lai
- [ ]  dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text



```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
