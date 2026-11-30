# 🚀 PyDataClean: Thư viện làm sạch dữ liệu tự động cho Python

[![CI](https://github.com/ZeronKT205/pydataclean/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeronKT205/pydataclean/actions/workflows/ci.yml)
[![Docs](https://github.com/ZeronKT205/pydataclean/actions/workflows/docs-ci.yml/badge.svg)](https://github.com/ZeronKT205/pydataclean/actions/workflows/docs-ci.yml)
[![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)](https://github.com/ZeronKT205/pydataclean/actions/workflows/ci.yml)
[![License](https://img.shields.io/github/license/ZeronKT205/pydataclean)](LICENSE)
[![Version](https://img.shields.io/github/v/tag/ZeronKT205/pydataclean?label=version)](CHANGELOG.md)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)](pyproject.toml)

PyDataClean là thư viện Python siêu nhẹ giúp tự động hóa quá trình xử lý giá trị
khuyết thiếu (Missing Values) và chuẩn hóa kiểu dữ liệu cho Pandas DataFrame
trong 1 dòng lệnh.

## ⚡ QuickStart (Minimal Working Example - MWE)

```python
from pydataclean import AutoCleaner
import pandas as pd

# 1. Khởi tạo dữ liệu mẫu
df = pd.DataFrame({"name": ["Alice", "Bob", None], "age": [25, None, 30]})

# 2. Xử lý làm sạch tự động trong 1 dòng lệnh
clean_df = AutoCleaner().fit_transform(df)

print(clean_df)
```

Kết quả:

```text
      name   age
0    Alice  25.0
1      Bob  27.5
2  Unknown  30.0
```

Cột số được điền bằng trung vị (median), cột chữ được điền bằng `"Unknown"`.
DataFrame gốc `df` không bị thay đổi.

## 📦 Cài đặt

Yêu cầu Python 3.10 trở lên. Gói chưa được phát hành lên PyPI, hãy cài trực tiếp
từ GitHub theo tag phiên bản:

```bash
pip install "git+https://github.com/ZeronKT205/pydataclean.git@v1.2.1"
```

## 📚 Tài liệu chi tiết

Đọc tài liệu đầy đủ tại: <https://zeronkt205.github.io/pydataclean/>

Tài liệu được tổ chức theo khung Diátaxis gồm 4 phần: Tutorials, How-To Guides,
Technical Reference và Explanation.

## 🤝 Đóng góp

Vui lòng đọc [CONTRIBUTING.md](CONTRIBUTING.md) trước khi gửi Pull Request.
Lịch sử thay đổi nằm trong [CHANGELOG.md](CHANGELOG.md). Báo cáo lỗ hổng bảo mật
theo hướng dẫn trong [SECURITY.md](SECURITY.md).

## 📜 Giấy phép

Dự án được phát hành theo giấy phép [MIT License](LICENSE).
