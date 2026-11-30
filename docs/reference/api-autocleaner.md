# AutoCleaner API

Tài liệu tra cứu cho phiên bản **1.2.x**. Mọi tên đều được xuất từ gói gốc:

```text
from pydataclean import AutoCleaner, clean, detect_outliers
```

## `AutoCleaner`

```text
AutoCleaner(
    numeric_strategy: str = "median",
    categorical_fill: Any = "Unknown",
    null_values: Iterable[Any] | None = None,
    convert_dtypes: bool = True,
)
```

### Tham số khởi tạo

| Tham số | Kiểu | Mặc định | Mô tả |
| --- | --- | --- | --- |
| `numeric_strategy` | `str` | `"median"` | Cách tính giá trị điền cho cột số. Chỉ nhận `"median"` hoặc `"mean"`. |
| `categorical_fill` | `Any` | `"Unknown"` | Giá trị điền cho mọi cột không phải số. |
| `null_values` | `Iterable[Any]` hoặc `None` | `None` | Các giá trị cần coi là khuyết thiếu, ngoài `None` và `NaN`. Giá trị số khớp cả dạng chuỗi của nó, ví dụ `-999` khớp `"-999"`. |
| `convert_dtypes` | `bool` | `True` | Nếu `True`: cắt khoảng trắng hai đầu chuỗi, coi chuỗi rỗng là khuyết thiếu, đổi cột chuỗi toàn số sang kiểu số. |

### Phương thức

| Phương thức | Trả về | Mô tả |
| --- | --- | --- |
| `fit(data_frame)` | `AutoCleaner` | Học giá trị điền cho từng cột và lưu vào `fill_values_`. Trả về chính đối tượng. |
| `transform(data_frame)` | `pandas.DataFrame` | Trả về một DataFrame **mới** đã được điền. Không sửa DataFrame đầu vào. Cột không có trong lúc `fit` được giữ nguyên. |
| `fit_transform(data_frame)` | `pandas.DataFrame` | Tương đương `fit(data_frame).transform(data_frame)`. |

### Thuộc tính sau khi fit

| Thuộc tính | Kiểu | Mô tả |
| --- | --- | --- |
| `fill_values_` | `dict[str, Any]` hoặc `None` | Ánh xạ tên cột sang giá trị điền. Là `None` trước khi gọi `fit`. Cột số toàn khuyết thiếu có giá trị `NaN` và sẽ không được điền. |
| `report_` | `dict[str, int]` | Ánh xạ tên cột sang số ô đã điền ở lần `transform` gần nhất. Cột không có ô nào được điền sẽ không xuất hiện. |

### Ngoại lệ

| Ngoại lệ | Khi nào |
| --- | --- |
| `ValueError` | `numeric_strategy` không phải `"median"` hay `"mean"`. |
| `RuntimeError` | Gọi `transform` trước `fit`. |
| `TypeError` | `data_frame` không phải `pandas.DataFrame`, hoặc truyền cả `data_frame` lẫn `df_input`. |

## `clean`

```text
clean(data_frame: pandas.DataFrame, **kwargs) -> pandas.DataFrame
```

Hàm tiện ích, tương đương `AutoCleaner(**kwargs).fit_transform(data_frame)`.
Mọi tham số khởi tạo của `AutoCleaner` đều truyền được qua `**kwargs`.

## `detect_outliers`

Chưa phát hành, có trên nhánh `main` (mục `[Unreleased]` của CHANGELOG).

```text
detect_outliers(
    data_frame: pandas.DataFrame,
    columns: Iterable[str] | None = None,
    factor: float = 1.5,
) -> pandas.DataFrame
```

Đánh dấu giá trị nằm ngoài khoảng `[Q1 - factor*IQR, Q3 + factor*IQR]`, với
`IQR = Q3 - Q1`.

| Tham số | Kiểu | Mặc định | Mô tả |
| --- | --- | --- | --- |
| `data_frame` | `pandas.DataFrame` | bắt buộc | Dữ liệu cần kiểm tra. Không bị thay đổi. |
| `columns` | `Iterable[str]` hoặc `None` | `None` | Các cột cần kiểm tra. `None` nghĩa là mọi cột số. |
| `factor` | `float` | `1.5` | Hệ số nhân IQR. `3` thường dùng để chỉ bắt ngoại lai cực đoan. |

Trả về DataFrame kiểu `bool`, cùng index, chỉ gồm các cột đã kiểm tra. Giá trị
khuyết thiếu luôn là `False`.

| Ngoại lệ | Khi nào |
| --- | --- |
| `TypeError` | `data_frame` không phải DataFrame, hoặc cột trong `columns` không phải kiểu số. |
| `ValueError` | `factor` nhỏ hơn hoặc bằng 0. |

```python
import pandas as pd
from pydataclean import detect_outliers

salaries = pd.DataFrame({"salary": [10, 11, 12, 13, 500, None]})
print(detect_outliers(salaries))
```

```text
   salary
0   False
1   False
2   False
3   False
4    True
5   False
```

## Thay đổi phá vỡ tương thích và deprecation

| Thành phần | Trạng thái | Thay thế | Bị xóa ở |
| --- | --- | --- | --- |
| Tham số `df_input` của `fit`, `transform`, `fit_transform`, `clean` | Deprecated từ 1.2.0, phát `DeprecationWarning` | `data_frame` | 2.0.0 |
| Giá trị mặc định `numeric_strategy="mean"` | Đổi thành `"median"` ở 1.2.0 | Truyền `numeric_strategy="mean"` nếu cần hành vi cũ | Không áp dụng |

Ví dụ cảnh báo khi dùng tên tham số cũ:

```python
import warnings
import pandas as pd
from pydataclean import clean

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    clean(df_input=pd.DataFrame({"x": [1, None]}))

print(caught[0].category.__name__)
print(caught[0].message)
```

```text
DeprecationWarning
clean: tham số 'df_input' đã lỗi thời, hãy dùng 'data_frame'. 'df_input' sẽ bị xóa ở phiên bản 2.0.0.
```
