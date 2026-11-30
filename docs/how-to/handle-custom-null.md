# Cách xử lý giá trị Null tùy chỉnh

Hướng dẫn này dành cho trường hợp dữ liệu không dùng ô trống mà dùng một giá trị
đặc biệt để đánh dấu "không có dữ liệu", ví dụ `"N/A"`, `"?"` hoặc `-999`.

Yêu cầu: bạn đã biết dùng `AutoCleaner` cơ bản
(xem [Bài học đầu tiên](../tutorials/first-clean.md)).

## Vấn đề

Tệp CSV dưới đây có 3 cách ghi "không có dữ liệu": `N/A`, `-999` và `?`.
Mã sinh viên có số 0 ở đầu cần được giữ nguyên.

```python
import io
import pandas as pd

csv = io.StringIO(
    "student_id,score,class\n"
    "001,8.5,A1\n"
    "002,N/A,A2\n"
    "003,-999,?\n"
    "004,7.0,A1\n"
)
raw = pd.read_csv(csv, dtype={"student_id": str}, keep_default_na=False)
print(raw)
```

```text
  student_id score class
0        001   8.5    A1
1        002   N/A    A2
2        003  -999     ?
3        004   7.0    A1
```

Nếu làm sạch ngay, `-999` sẽ bị coi là một điểm số hợp lệ và kéo lệch kết quả.

## Bước 1: Khai báo các giá trị cần coi là khuyết thiếu

Truyền danh sách vào tham số `null_values`. Giá trị số như `-999` cũng khớp với
chuỗi `"-999"` đọc từ CSV.

```python
from pydataclean import AutoCleaner

cleaner = AutoCleaner(null_values=["N/A", "?", -999])
```

## Bước 2: Giữ nguyên cột mã định danh

Mặc định `convert_dtypes=True` sẽ đổi cột chuỗi toàn số thành kiểu số, khiến
`"001"` thành `1`. Hãy đưa cột mã vào index trước khi làm sạch:

```python
result = cleaner.fit_transform(raw.set_index("student_id"))
print(result)
```

```text
            score    class
student_id
001          8.50       A1
002          7.75       A2
003          7.75  Unknown
004          7.00       A1
```

Điểm của sinh viên 002 và 003 được điền bằng trung vị 7.75 của các điểm hợp lệ.
Lớp của sinh viên 003 được điền `Unknown`. Mã sinh viên vẫn giữ số 0 ở đầu.

## Bước 3: Kiểm tra số ô đã xử lý

```python
print(cleaner.report_)
```

```text
{'score': 2, 'class': 1}
```

## Biến thể: tắt chuyển đổi kiểu cho toàn bộ bảng

Nếu mọi cột chữ đều phải giữ nguyên dạng chuỗi, ví dụ mã bưu chính, hãy dùng
`convert_dtypes=False`:

```python
codes = pd.DataFrame({"zip": ["01000", "70000", None]})
print(AutoCleaner(convert_dtypes=False).fit_transform(codes))
```

```text
       zip
0    01000
1    70000
2  Unknown
```

## Xem thêm

- [AutoCleaner API](../reference/api-autocleaner.md): mô tả đầy đủ `null_values`
  và `convert_dtypes`.
- [Kiến trúc & Thuật toán](../explanation/architecture-design.md): vì sao giá trị
  mặc định là trung vị.
