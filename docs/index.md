# PyDataClean

PyDataClean là thư viện Python siêu nhẹ giúp tự động xử lý giá trị khuyết thiếu
(Missing Values) và chuẩn hóa kiểu dữ liệu cho Pandas DataFrame trong 1 dòng lệnh.

```python
from pydataclean import AutoCleaner
import pandas as pd

df = pd.DataFrame({"name": ["Alice", "Bob", None], "age": [25, None, 30]})
print(AutoCleaner().fit_transform(df))
```

```text
      name   age
0    Alice  25.0
1      Bob  27.5
2  Unknown  30.0
```

## Tài liệu này được tổ chức thế nào

Tài liệu tuân theo khung [Diátaxis](https://diataxis.fr/), chia nội dung theo
**nhu cầu của người đọc** thay vì theo cấu trúc code.

| Bạn muốn... | Đọc phần | Đặc điểm |
| --- | --- | --- |
| Lần đầu làm quen, học từng bước | [🎓 Tutorials](tutorials/first-clean.md) | Hướng dẫn cầm tay, có kết quả mong đợi ở mỗi bước |
| Giải quyết một việc cụ thể | [💡 How-To Guides](how-to/handle-custom-null.md) | Công thức ngắn, giả định bạn đã biết dùng thư viện |
| Tra cứu tham số, kiểu dữ liệu, lỗi | [📖 Technical Reference](reference/api-autocleaner.md) | Đầy đủ, chính xác, không giải thích dài |
| Hiểu vì sao thư viện thiết kế như vậy | [🧠 Explanation](explanation/architecture-design.md) | Bàn về lý do, đánh đổi và giới hạn |

## Cài đặt nhanh

```bash
pip install "git+https://github.com/ZeronKT205/pydataclean.git@v1.2.1"
```

Mã nguồn: <https://github.com/ZeronKT205/pydataclean>
