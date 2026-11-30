# Changelog

Tất cả các thay đổi đáng chú ý của dự án này sẽ được ghi nhận tại đây.
Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
và dự án tuân theo [Semantic Versioning](https://semver.org/lang/vi/).

## [Unreleased]

### Added

- Hàm `detect_outliers()` đánh dấu giá trị ngoại lai theo quy tắc IQR
  (Tukey's fences), có thể chọn cột và hệ số `factor` (#5).

## [1.2.1] - 2026-11-30

### Fixed

- Tương thích pandas 3: cột chuỗi kiểu `str` (StringDtype) nay được chuyển đổi kiểu
  và so khớp `null_values` giống cột `object` của pandas 2.
- Sửa liên kết hỏng tới Keep a Changelog trong `CHANGELOG.md`, do CI lychee phát hiện.

## [1.2.0] - 2026-11-30

### Added

- Tham số `convert_dtypes` (mặc định `True`): chuỗi rỗng hoặc chỉ có khoảng trắng
  được coi là khuyết thiếu, cột chuỗi chứa toàn số được chuyển sang kiểu số.
- Thuộc tính `report_` cho biết số ô đã được điền ở mỗi cột.
- Hỗ trợ chính thức Python 3.12, được kiểm thử trên CI cùng Python 3.10 và 3.11.
- Bộ tài liệu MkDocs theo khung Diátaxis, tự động deploy lên GitHub Pages.

### Changed

- Đổi tên tham số `df_input` thành `data_frame` trong `fit()`, `transform()`,
  `fit_transform()` và `clean()`.
- Chiến lược mặc định cho cột số đổi từ `"mean"` sang `"median"` để ít bị ảnh hưởng
  bởi giá trị ngoại lai.

### Deprecated

- Tham số `df_input` vẫn dùng được nhưng phát `DeprecationWarning`. Tham số này sẽ bị
  xóa ở phiên bản 2.0.0.

### Removed

- Ngừng hỗ trợ Python 3.8 và 3.9. Phiên bản tối thiểu hiện là Python 3.10.

### Fixed

- `fit()` với `numeric_strategy="median"` không còn phát
  `RuntimeWarning: Mean of empty slice` khi gặp cột số toàn giá trị khuyết thiếu.
  Cột đó được giữ nguyên.
- `null_values` khớp cả dạng chuỗi của giá trị số. Ví dụ `-999` nay khớp với `"-999"`
  khi dữ liệu được đọc từ CSV dưới dạng chuỗi.

### Security

- Ghim mọi GitHub Action theo commit SHA đầy đủ và bật Dependabot để giảm rủi ro
  tấn công chuỗi cung ứng qua thẻ tag bị chiếm đoạt.

## [1.1.0] - 2026-11-30

### Added

- Tham số `null_values` để coi các giá trị tùy chỉnh như `"N/A"`, `"?"` hay `-999`
  là khuyết thiếu.

### Fixed

- `transform()` không còn sửa trực tiếp DataFrame đầu vào của người dùng mà trả về
  một bản sao mới.

## [1.0.0] - 2026-11-30

### Added

- Lớp `AutoCleaner` với các phương thức `fit()`, `transform()`, `fit_transform()`.
- Điền cột số bằng `"mean"` hoặc `"median"`, điền cột chữ bằng một hằng số.
- Hàm tiện ích `clean()` làm sạch DataFrame trong một lệnh.

[Unreleased]: https://github.com/ZeronKT205/pydataclean/compare/v1.2.1...HEAD
[1.2.1]: https://github.com/ZeronKT205/pydataclean/compare/v1.2.0...v1.2.1
[1.2.0]: https://github.com/ZeronKT205/pydataclean/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/ZeronKT205/pydataclean/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/ZeronKT205/pydataclean/releases/tag/v1.0.0
