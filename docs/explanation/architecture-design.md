# Kiến trúc & Thuật toán

Trang này giải thích **vì sao** PyDataClean được thiết kế như hiện tại. Đây không
phải hướng dẫn sử dụng. Muốn làm theo từng bước, hãy đọc
[Bài học đầu tiên](../tutorials/first-clean.md).

## Vì sao tách `fit` và `transform`

PyDataClean mượn mô hình `fit` / `transform` của scikit-learn. Giá trị điền được
**học** từ một tập dữ liệu, rồi **áp dụng** cho tập khác.

Lý do quan trọng nhất là tránh rò rỉ dữ liệu (data leakage) trong học máy. Nếu
tính trung vị trên cả tập kiểm thử, thông tin của tập kiểm thử đã lọt vào quá trình
huấn luyện, khiến kết quả đánh giá đẹp hơn thực tế.

```python
import pandas as pd
from pydataclean import AutoCleaner

train = pd.DataFrame({"age": [20, 30, None]})
test = pd.DataFrame({"age": [None, 90]})

cleaner = AutoCleaner().fit(train)   # chỉ học từ tập huấn luyện
print(cleaner.transform(test))
```

```text
    age
0  25.0
1  90.0
```

Ô trống của tập kiểm thử được điền bằng 25, là trung vị của **tập huấn luyện**.
Giá trị 90 của tập kiểm thử không ảnh hưởng tới giá trị điền.

## Vì sao mặc định là trung vị thay vì trung bình

Trung bình rất nhạy với giá trị ngoại lai. Một mức lương nhập nhầm là 500 có thể
kéo trung bình lên gấp 9 lần, còn trung vị gần như không đổi:

```python
salaries = pd.DataFrame({"salary": [10, 11, 12, 13, 500, None]})
print(AutoCleaner(numeric_strategy="mean").fit_transform(salaries)["salary"].iloc[-1])
print(AutoCleaner(numeric_strategy="median").fit_transform(salaries)["salary"].iloc[-1])
```

```text
109.2
12.0
```

Dữ liệu thực tế hiếm khi sạch ngoại lai, nên từ phiên bản 1.2.0 trung vị trở thành
mặc định. Trung bình vẫn được giữ cho dữ liệu đã biết là phân phối chuẩn.

## Vì sao cột chữ được điền bằng hằng số, không phải giá trị phổ biến nhất

Điền bằng giá trị phổ biến nhất (mode) sẽ âm thầm tạo ra dữ liệu giả. Nếu 60% sinh
viên ở Hà Nội, mọi ô trống đều thành Hà Nội, làm sai lệch thống kê theo hướng có
sẵn. Hằng số `"Unknown"` giữ lại dấu vết rằng dữ liệu đã bị thiếu, để người phân
tích tự quyết định cách xử lý.

## Vì sao `transform` luôn trả về bản sao

Bản 1.0.0 điền trực tiếp vào DataFrame đầu vào, khiến người dùng mất dữ liệu gốc mà
không hề hay biết. Từ 1.1.0, mọi thao tác đều làm trên bản sao. Cách làm này tốn
thêm bộ nhớ bằng một lần kích thước bảng, nhưng đổi lại hàm không có tác dụng phụ
và dễ suy luận hơn.

## Vì sao đổi `df_input` thành `data_frame` theo lộ trình deprecation

Tên `df_input` lặp từ "input" vốn đã hiển nhiên, và khác cách đặt tên của pandas.
Đổi tên ngay lập tức sẽ làm hỏng mã của mọi người dùng hiện tại. Vì vậy dự án áp
dụng lộ trình 3 bước theo Semantic Versioning:

1. **1.2.0 (minor):** thêm `data_frame`, giữ `df_input` nhưng phát `DeprecationWarning`.
2. **Các bản 1.x tiếp theo:** người dùng có thời gian sửa mã theo cảnh báo.
3. **2.0.0 (major):** xóa hẳn `df_input`.

## Giới hạn hiện tại

- Mọi cột số dùng chung một chiến lược. Chưa thể chọn chiến lược riêng cho từng cột.
- `null_values` áp dụng cho toàn bảng, chưa thể khai báo riêng theo cột.
- `detect_outliers()` (chưa phát hành) chỉ **đánh dấu** ngoại lai. Thư viện không tự xóa
  hay thay thế chúng, vì một giá trị bất thường có thể là lỗi nhập liệu nhưng cũng có
  thể là dữ liệu thật quan trọng. Quyết định đó thuộc về người phân tích.
