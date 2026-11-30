# Bài học đầu tiên: làm sạch bảng điểm danh sinh viên

Trong bài này, bạn sẽ làm sạch một bảng dữ liệu nhỏ có ô bị trống. Bạn không cần
biết trước gì về PyDataClean, chỉ cần biết chạy một đoạn Python.

Thời gian: khoảng 10 phút.

## Bước 1: Cài đặt

Mở terminal và chạy:

```bash
pip install "git+https://github.com/ZeronKT205/pydataclean.git@v1.2.1"
```

Lệnh này cài PyDataClean cùng `pandas` và `numpy`.

## Bước 2: Tạo dữ liệu có ô trống

Tạo tệp `first_clean.py` và chép đoạn sau vào:

```python
import pandas as pd

df = pd.DataFrame({
    "name": ["An", "Bình", None, "Dũng"],
    "age": [20, None, 22, 35],
    "city": ["Hà Nội", "Đà Nẵng", None, "Huế"],
})
print(df)
```

Chạy tệp, bạn sẽ thấy:

```text
   name   age     city
0    An  20.0   Hà Nội
1  Bình   NaN  Đà Nẵng
2   NaN  22.0      NaN
3  Dũng  35.0      Huế
```

Có 3 ô trống: một tên, một tuổi và một thành phố. Pandas hiển thị ô trống là
`NaN`.

Các kết quả trong tài liệu được tạo với pandas 3.x. Nếu bạn dùng pandas 2.x,
ô trống ở cột chữ sẽ hiển thị là `None`.

## Bước 3: Làm sạch bằng AutoCleaner

Thêm đoạn sau vào cuối tệp rồi chạy lại:

```python
from pydataclean import AutoCleaner

cleaner = AutoCleaner()
clean_df = cleaner.fit_transform(df)
print(clean_df)
```

Phần mới được in ra:

```text
      name   age     city
0       An  20.0   Hà Nội
1     Bình  22.0  Đà Nẵng
2  Unknown  22.0  Unknown
3     Dũng  35.0      Huế
```

Bạn vừa làm sạch xong bảng dữ liệu. Hãy để ý hai điều:

- Tuổi bị trống được điền bằng **22**, là trung vị (median) của 20, 22 và 35.
- Tên và thành phố bị trống được điền bằng chữ **Unknown**.

## Bước 4: Xem thư viện đã điền bao nhiêu ô

Thêm dòng sau rồi chạy lại:

```python
print(cleaner.report_)
```

```text
{'name': 1, 'age': 1, 'city': 1}
```

Mỗi cột có đúng 1 ô đã được điền.

## Bước 5: Kiểm tra dữ liệu gốc vẫn còn nguyên

Thêm dòng cuối cùng:

```python
print(df.isna().sum().sum())
```

```text
3
```

Bảng gốc `df` vẫn còn 3 ô trống. `fit_transform()` luôn trả về một bảng **mới**,
nên bạn không bao giờ mất dữ liệu ban đầu.

## Bạn đã học được gì

- Tạo `AutoCleaner()` và gọi `fit_transform()` để làm sạch DataFrame.
- Cột số được điền bằng trung vị, cột chữ được điền bằng `"Unknown"`.
- Thuộc tính `report_` cho biết số ô đã điền ở từng cột.

## Bước tiếp theo

- Dữ liệu dùng `"N/A"`, `"?"` hay `-999` để đánh dấu ô trống? Xem
  [Xử lý Null tùy chỉnh](../how-to/handle-custom-null.md).
- Muốn biết mọi tham số của `AutoCleaner`? Xem
  [AutoCleaner API](../reference/api-autocleaner.md).
