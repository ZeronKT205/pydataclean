## Mô tả thay đổi

<!-- Thay đổi gì, vì sao. Liên kết Issue nếu có, ví dụ "Closes #12". -->

## Definition of Done

- [ ] Có test cho thay đổi, `pytest --cov=pydataclean --cov-fail-under=100` đạt.
- [ ] Đã cập nhật README, Tutorial, How-To, Reference nếu thay đổi API công khai.
- [ ] Ví dụ trong tài liệu vẫn chạy (`pytest tests/test_docs_examples.py`).
- [ ] Đã thêm mục vào `[Unreleased]` trong `CHANGELOG.md`.
- [ ] Đổi tên hoặc bỏ tham số có kèm `DeprecationWarning`.
- [ ] Commit theo Conventional Commits.
