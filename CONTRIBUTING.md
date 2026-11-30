# Hướng dẫn đóng góp cho PyDataClean

Cảm ơn bạn đã quan tâm tới dự án. Tài liệu này mô tả cách dựng môi trường,
quy chuẩn commit và các bước bắt buộc trước khi gửi Pull Request (PR).

## 1. Dựng môi trường phát triển

Yêu cầu: Git, Python 3.10 trở lên.

```bash
git clone https://github.com/ZeronKT205/pydataclean.git
cd pydataclean
python -m venv .venv
```

Kích hoạt môi trường ảo:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

Cài thư viện ở chế độ phát triển, kèm công cụ kiểm thử và công cụ dựng tài liệu:

```bash
pip install -e ".[dev,docs]"
```

## 2. Quy chuẩn commit (Conventional Commits)

Mỗi commit có dạng `<type>(<scope>): <mô tả ngắn>`. Phần scope là tùy chọn.

| Type | Khi nào dùng | Ví dụ |
| --- | --- | --- |
| `feat` | Thêm tính năng mới | `feat: support custom null markers via null_values` |
| `fix` | Sửa lỗi | `fix: transform() no longer mutates the caller's DataFrame` |
| `docs` | Chỉ thay đổi tài liệu | `docs: add how-to guide for custom null values` |
| `test` | Thêm hoặc sửa test | `test: cover all-null numeric columns` |
| `refactor` | Đổi cấu trúc code, không đổi hành vi | `refactor: extract _prepare()` |
| `ci` | Thay đổi workflow CI/CD | `ci: pin actions by commit SHA` |
| `chore` | Việc lặt vặt khác | `chore: bump version to 1.2.0` |

Thay đổi phá vỡ tương thích phải có dấu `!` sau type hoặc dòng
`BREAKING CHANGE:` trong thân commit, ví dụ `feat!: drop Python 3.9`.

## 3. Kiểm tra trước khi gửi PR

Chạy toàn bộ test. CI yêu cầu độ phủ 100%:

```bash
pytest --cov=pydataclean --cov-fail-under=100
```

Mọi đoạn mã `python` trong README và thư mục `docs/` đều được chạy thật bởi
`tests/test_docs_examples.py`. Nếu ngay sau đoạn mã có khối `text`, kết quả in ra
phải khớp với khối đó.

Dựng thử trang tài liệu và xem trước tại <http://127.0.0.1:8000>:

```bash
mkdocs build --strict
mkdocs serve
```

Kiểm tra cú pháp Markdown (cần Node.js):

```bash
npx markdownlint-cli "docs/" README.md CONTRIBUTING.md CHANGELOG.md SECURITY.md
```

## 4. Definition of Done cho một PR

Một PR chỉ được merge khi đáp ứng đủ các điều kiện sau:

- [ ] Code có test đi kèm, toàn bộ test đạt và độ phủ vẫn là 100%.
- [ ] Mọi thay đổi API công khai (tên hàm, tham số, giá trị mặc định) đã được cập nhật
  trong README, Tutorial, How-To và Reference.
- [ ] Các đoạn mã ví dụ trong tài liệu vẫn chạy và in đúng kết quả.
- [ ] `CHANGELOG.md` có mục mới trong phần `[Unreleased]`.
- [ ] Đổi tên hoặc bỏ tham số thì phải giữ tên cũ kèm `DeprecationWarning` ít nhất
  một phiên bản minor.
- [ ] Workflow `CI` và `Documentation Quality & Deploy CI` đều xanh.
- [ ] Có ít nhất 1 Maintainer duyệt.

## 5. Quy trình phát hành

1. Chuyển các mục trong `[Unreleased]` của `CHANGELOG.md` sang phiên bản mới.
2. Tăng `version` trong `pyproject.toml` và `__version__` theo SemVer.
3. Commit `chore: release vX.Y.Z`, gắn tag `vX.Y.Z` và push kèm tag.
