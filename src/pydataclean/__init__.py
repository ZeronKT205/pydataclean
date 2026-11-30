"""PyDataClean: thư viện làm sạch dữ liệu tự động cho Pandas."""

from .cleaner import AutoCleaner, clean, detect_outliers

__all__ = ["AutoCleaner", "clean", "detect_outliers"]
__version__ = "1.2.1"
