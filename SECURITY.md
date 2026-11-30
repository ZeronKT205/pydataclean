# Chính sách bảo mật

## Các phiên bản được hỗ trợ

| Phiên bản | Nhận bản vá bảo mật |
| --- | --- |
| 1.2.x | ✅ Có |
| 1.1.x | ✅ Có, tới khi phát hành 1.3.0 |
| < 1.1 | ❌ Không |

## Báo cáo lỗ hổng

**Không** báo cáo lỗ hổng bảo mật qua Issue công khai.

Hãy dùng tính năng báo cáo riêng tư của GitHub:

1. Mở tab **Security** của repository.
2. Chọn **Report a vulnerability**.
3. Mô tả lỗ hổng, phiên bản bị ảnh hưởng, các bước tái hiện và mức độ ảnh hưởng.

Liên kết trực tiếp:
<https://github.com/ZeronKT205/pydataclean/security/advisories/new>

## Quy trình xử lý

| Mốc | Cam kết |
| --- | --- |
| Xác nhận đã nhận báo cáo | Trong vòng 3 ngày làm việc |
| Đánh giá mức độ nghiêm trọng (CVSS) | Trong vòng 7 ngày |
| Phát hành bản vá cho lỗi mức High hoặc Critical | Trong vòng 30 ngày |
| Công bố GitHub Security Advisory | Sau khi bản vá được phát hành |

Người báo cáo sẽ được ghi nhận trong advisory nếu đồng ý.

## Phạm vi

PyDataClean chỉ xử lý dữ liệu trong bộ nhớ và không thực hiện kết nối mạng.
Các lỗ hổng trong thư viện phụ thuộc như `pandas` hoặc `numpy` nên được báo cáo
cho dự án tương ứng. Dependabot của repository sẽ đề xuất nâng cấp khi có bản vá.
