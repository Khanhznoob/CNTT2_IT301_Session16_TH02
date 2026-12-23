# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lô theo hạn dùng** | Chọn `1` (chuỗi) | Danh sách lô xếp hạn dùng tăng dần (cùng hạn thì theo mã lô tăng dần), định dạng `<mã lô> \| <tên thuốc> \| <hạn dùng>`. | Bẫy 3 (cùng hạn dùng): mã nhỏ hơn đứng trước. Nếu kho trống: không in dòng nào. |
| **2. Nhập lô mới** | Chọn `2`; `code` (chuỗi), `drug` (chuỗi), `date_text` (chuỗi) | `Đã nhập lô <MÃ LÔ>` và thêm `[MÃ LÔ, tên thuốc, hạn dùng]` vào cuối danh sách gốc. | Bẫy 1 (ngày sai dạng/phạm vi): `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`<br>Bẫy 2 (mã trùng, không phân biệt hoa thường): `Lỗi: Mã lô đã có: <MÃ LÔ>`<br>Mã trống: `Lỗi: Mã lô không được để trống`<br>Tên thuốc trống: `Lỗi: Tên thuốc không được để trống` |
| **3. Xuất lô hết hạn trước** | Chọn `3` (chuỗi) | `Xuất lô <mã> (<tên thuốc>, hạn <hạn dùng>)` và xóa lô đó khỏi kho. | Bẫy 3 (cùng hạn dùng): xuất lô có mã nhỏ hơn trước.<br>Bẫy 4 (kho trống): `Lỗi: Kho trống` |
| **4. Lô đã hết hạn tính đến ngày** | Chọn `4`; `today_text` (chuỗi) | Danh sách lô có hạn dùng **trước** `today_text` (`hạn dùng < today`), xếp tăng dần theo hạn dùng và mã lô. | Bẫy 1 (ngày sai dạng): `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`<br>Bẫy 4 (ranh giới ngày: hạn dùng bằng đúng ngày kiểm tra chưa tính là hết hạn; không có lô nào): `Không có lô hết hạn` |
| **5. Thoát** | Chọn `5` (chuỗi) | `Còn <n> lô trong kho. Tạm biệt!` và thoát vòng lặp. | Chọn ngoài `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Bắt đầu
Khởi tạo lots = make_lots()
Lặp vô hạn:
    In menu chính (show_menu)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    Nếu choice == "1":
        Gọi rows = sort_by_expiry(lots)
        In danh sách bằng show_lots(rows)
    Ngược lại nếu choice == "2":
        Đọc code, drug, date_text
        Thử:
            real_code = add_lot(lots, code, drug, date_text)
            In "Đã nhập lô " + real_code
        Bắt ValueError as error:
            In "Lỗi: " + str(error)
    Ngược lại nếu choice == "3":
        Thử:
            code, drug, date = next_to_sell(lots)
            In "Xuất lô {code} ({drug}, hạn {date})"
        Bắt ValueError as error:
            In "Lỗi: " + str(error)
    Ngược lại nếu choice == "4":
        Đọc today_text
        Thử:
            rows = expired(lots, today_text)
            Nếu rows rỗng:
                In "Không có lô hết hạn"
            Ngược lại:
                In danh sách bằng show_lots(rows)
        Bắt ValueError as error:
            In "Lỗi: " + str(error)
    Ngược lại nếu choice == "5":
        In "Còn {len(lots)} lô trong kho. Tạm biệt!"
        Thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
Kết thúc
```

## 3. So sánh ngày dạng chuỗi

- **Vì sao `YYYY-MM-DD` so sánh như chuỗi đúng thứ tự ngày?**
  - Chuỗi được sắp xếp theo thứ tự đơn vị thời gian từ lớn nhất đến nhỏ nhất (**Năm → Tháng → Ngày**), và từng thành phần đều được đệm đủ chữ số bằng số `0` ở đầu (4 chữ số năm, 2 chữ số tháng, 2 chữ số ngày).
  - Khi Python so sánh hai chuỗi theo bảng mã ASCII từ trái sang phải, nó sẽ so sánh năm trước; nếu bằng năm mới so tháng; nếu bằng tháng mới so ngày. Điều này trùng khớp hoàn toàn với thứ tự thời gian thực tế.
- **Vì sao `DD/MM/YYYY` so sánh sai?**
  - Thành phần đứng đầu là **Ngày** (đơn vị nhỏ nhất), sau đó mới đến tháng và năm.
  - **Ví dụ**: So sánh hai ngày `01/12/2026` và `15/03/2026`. Khi so chuỗi, Python thấy ký tự đầu `'0' < '1'` nên kết luận `"01/12/2026" < "15/03/2026"` (sai hoàn toàn vì tháng 12/2026 diễn ra sau tháng 3/2026). Với định dạng chuẩn `"2026-12-01"` và `"2026-03-15"`, Python so sánh đúng phần tháng `'1' > '0'` nên `"2026-03-15" < "2026-12-01"`.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

### Giải thuật từng bước (trên bản chép)
- **B1**: Chép sâu từng lô để không sửa `lots` gốc: `result = [lot[:] for lot in lots]`, lấy `n = len(result)`.
- **B2**: Lặp `i` từ `1` đến `n - 1`:
  - **B3**: Lưu phần tử đang xét `current = result[i]`, `cur_date = current[2]`, `cur_code = current[0]`.
  - **B4**: Đặt `j = i - 1`.
  - **B5**: Trong khi `j >= 0` và `(result[j][2] > cur_date hoặc (result[j][2] == cur_date và result[j][0] > cur_code))`:
    - Dịch chuyển phần tử sang phải: `result[j + 1] = result[j]`.
    - Giảm `j = j - 1`.
  - **B6**: Chèn `current` vào vị trí đúng: `result[j + 1] = current`.
- **B7**: Trả về `result`.

### Lưu đồ (Flowchart)
```text
[Bắt đầu]
    |
    v
[Chép từng lô: result = [lot[:] for lot in lots]]
[n = len(result); i = 1]
    |
    v
<i < n ?> ---(Không)---> [Trả về result] ---> [Kết thúc]
    | (Có)
    v
[current = result[i]; j = i - 1]
    |
    v
<j >= 0 và khóa[j] > khóa[current] ?> ---(Không)---> [result[j + 1] = current]
    | (Có)                                                      |
    v                                                           v
[result[j + 1] = result[j]; j = j - 1]                   [i = i + 1]
    |                                                           |
    +--- (quay lại kiểm tra while)                              +--- (quay lại <i < n ?>)
```

### Số phép so sánh
- **Khi danh sách đã xếp tăng dần (tốt nhất)**: Mỗi phần tử $i$ chỉ so sánh đúng $1$ lần với phần tử đứng trước rồi dừng vòng lặp `while`.
  - Tổng số phép so sánh: $n - 1 \in O(n)$.
- **Khi gần xếp xong (Bẫy 5 — 3.000 lô đã xếp + 1 lô lệch ở cuối)**:
  - $2.999$ lô đầu: mỗi lô tốn $1$ phép so sánh.
  - Lô thứ $3.001$ bị lệch về đầu: tốn tối đa $3.000$ phép so sánh.
  - Tổng số phép so sánh chỉ khoảng $2999 + 3000 = 5999$ phép, chạy rất nhanh dưới $1$ giây.
- **Khi xếp ngược hoàn toàn (xấu nhất)**: Mỗi phần tử $i$ phải so sánh và dịch chuyển qua tất cả $i$ phần tử đứng trước.
  - Tổng số phép so sánh: $\frac{n(n - 1)}{2} \in O(n^2)$.