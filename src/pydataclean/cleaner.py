"""AutoCleaner: tự động xử lý giá trị khuyết thiếu cho Pandas DataFrame."""

from __future__ import annotations

import warnings
from collections.abc import Iterable
from typing import Any

import numpy as np
import pandas as pd

NUMERIC_STRATEGIES = ("mean", "median")


def _resolve_frame(data_frame: pd.DataFrame | None, df_input: pd.DataFrame | None,
                   where: str) -> pd.DataFrame:
    """Hỗ trợ tên tham số cũ ``df_input`` (deprecated từ 1.2.0, sẽ bỏ ở 2.0.0)."""
    if df_input is not None:
        warnings.warn(
            f"{where}: tham số 'df_input' đã lỗi thời, hãy dùng 'data_frame'. "
            "'df_input' sẽ bị xóa ở phiên bản 2.0.0.",
            DeprecationWarning,
            stacklevel=3,
        )
        if data_frame is not None:
            raise TypeError(f"{where}: chỉ truyền 'data_frame', không truyền cả 'df_input'.")
        data_frame = df_input
    if not isinstance(data_frame, pd.DataFrame):
        raise TypeError(f"{where}: 'data_frame' phải là pandas.DataFrame.")
    return data_frame


class AutoCleaner:
    """Học giá trị thay thế từ dữ liệu (``fit``) rồi điền vào chỗ khuyết (``transform``).

    Args:
        numeric_strategy: Cách tính giá trị điền cho cột số, ``"median"`` (mặc định) hoặc ``"mean"``.
        categorical_fill: Giá trị điền cho cột không phải số. Mặc định ``"Unknown"``.
        missing_values: Danh sách giá trị cần coi là khuyết thiếu, ví dụ ``["N/A", "?", -999]``.
        convert_dtypes: Nếu ``True``, chuỗi rỗng hoặc chỉ có khoảng trắng được coi là khuyết thiếu,
            và cột chuỗi chứa toàn số được chuyển sang kiểu số.

    Attributes:
        fill_values_: ``dict`` ánh xạ tên cột sang giá trị điền, có sau khi gọi ``fit``.
        report_: ``dict`` ánh xạ tên cột sang số ô đã được điền ở lần ``transform`` gần nhất.
    """

    def __init__(self, numeric_strategy: str = "median", categorical_fill: Any = "Unknown",
                 missing_values: Iterable[Any] | None = None, convert_dtypes: bool = True) -> None:
        if numeric_strategy not in NUMERIC_STRATEGIES:
            raise ValueError(f"numeric_strategy phải là một trong {NUMERIC_STRATEGIES}")
        self.numeric_strategy = numeric_strategy
        self.categorical_fill = categorical_fill
        self.missing_values = list(missing_values) if missing_values is not None else []
        self.convert_dtypes = convert_dtypes
        self.fill_values_: dict[str, Any] | None = None
        self.report_: dict[str, int] = {}

    def _prepare(self, data_frame: pd.DataFrame) -> pd.DataFrame:
        df = data_frame.copy()
        if self.missing_values:
            # Dữ liệu đọc từ CSV thường là chuỗi: -999 phải khớp cả "-999".
            markers = self.missing_values + [str(v) for v in self.missing_values if not isinstance(v, str)]
            df = df.replace(markers, np.nan).infer_objects()
        if self.convert_dtypes:
            for column in df.columns:
                # pandas 2 lưu chuỗi ở kiểu object, pandas 3 dùng kiểu "str" (StringDtype).
                if df[column].dtype == object or isinstance(df[column].dtype, pd.StringDtype):
                    stripped = df[column].map(lambda v: v.strip() if isinstance(v, str) else v)
                    stripped = stripped.replace("", np.nan)
                    numeric = pd.to_numeric(stripped, errors="coerce")
                    if stripped.notna().any() and numeric.notna().sum() == stripped.notna().sum():
                        df[column] = numeric
                    else:
                        df[column] = stripped
        return df

    def fit(self, data_frame: pd.DataFrame | None = None, *,
            df_input: pd.DataFrame | None = None) -> AutoCleaner:
        """Học giá trị điền cho từng cột. Trả về chính đối tượng để có thể gọi nối tiếp."""
        df = self._prepare(_resolve_frame(data_frame, df_input, "AutoCleaner.fit"))
        self.fill_values_ = {}
        for column in df.columns:
            series = df[column]
            if pd.api.types.is_numeric_dtype(series):
                # Cột toàn giá trị khuyết: không có gì để học, giữ nguyên NaN.
                self.fill_values_[column] = (getattr(series, self.numeric_strategy)()
                                             if series.notna().any() else np.nan)
            else:
                self.fill_values_[column] = self.categorical_fill
        return self

    def transform(self, data_frame: pd.DataFrame | None = None, *,
                  df_input: pd.DataFrame | None = None) -> pd.DataFrame:
        """Trả về một DataFrame **mới** đã được điền giá trị. DataFrame gốc không bị thay đổi."""
        if self.fill_values_ is None:
            raise RuntimeError("Hãy gọi fit() trước transform().")
        df = self._prepare(_resolve_frame(data_frame, df_input, "AutoCleaner.transform"))
        self.report_ = {}
        for column, value in self.fill_values_.items():
            if column in df.columns:
                missing = int(df[column].isna().sum())
                if missing and not pd.isna(value):
                    df[column] = df[column].fillna(value)
                    self.report_[column] = missing
        return df

    def fit_transform(self, data_frame: pd.DataFrame | None = None, *,
                      df_input: pd.DataFrame | None = None) -> pd.DataFrame:
        """Gọi ``fit`` rồi ``transform`` trên cùng một DataFrame."""
        df = _resolve_frame(data_frame, df_input, "AutoCleaner.fit_transform")
        return self.fit(df).transform(df)


def clean(data_frame: pd.DataFrame | None = None, *, df_input: pd.DataFrame | None = None,
          **kwargs: Any) -> pd.DataFrame:
    """Làm sạch DataFrame trong một lệnh: ``clean(df)`` tương đương ``AutoCleaner().fit_transform(df)``."""
    df = _resolve_frame(data_frame, df_input, "clean")
    return AutoCleaner(**kwargs).fit_transform(df)


def detect_outliers(data_frame: pd.DataFrame, columns: Iterable[str] | None = None,
                    factor: float = 1.5) -> pd.DataFrame:
    """Đánh dấu giá trị ngoại lai theo quy tắc IQR (Tukey's fences).

    Một giá trị là ngoại lai nếu nằm ngoài ``[Q1 - factor*IQR, Q3 + factor*IQR]``.
    Trả về DataFrame kiểu bool cùng index, chỉ gồm các cột số được kiểm tra.
    Giá trị khuyết thiếu không bao giờ bị coi là ngoại lai.
    """
    if not isinstance(data_frame, pd.DataFrame):
        raise TypeError("detect_outliers: 'data_frame' phải là pandas.DataFrame.")
    if factor <= 0:
        raise ValueError("detect_outliers: 'factor' phải lớn hơn 0.")
    selected = list(columns) if columns is not None else [
        c for c in data_frame.columns if pd.api.types.is_numeric_dtype(data_frame[c])
    ]
    mask = pd.DataFrame(index=data_frame.index)
    for column in selected:
        series = data_frame[column]
        if not pd.api.types.is_numeric_dtype(series):
            raise TypeError(f"detect_outliers: cột '{column}' không phải kiểu số.")
        q1, q3 = series.quantile(0.25), series.quantile(0.75)
        spread = factor * (q3 - q1)
        mask[column] = ((series < q1 - spread) | (series > q3 + spread)).fillna(False)
    return mask
