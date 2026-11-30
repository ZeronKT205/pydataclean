"""AutoCleaner: tự động xử lý giá trị khuyết thiếu cho Pandas DataFrame."""

from __future__ import annotations

import numpy as np
import pandas as pd

NUMERIC_STRATEGIES = ("mean", "median")


class AutoCleaner:
    """Học giá trị thay thế từ dữ liệu (fit) rồi điền vào chỗ khuyết (transform)."""

    def __init__(self, numeric_strategy="mean", categorical_fill="Unknown", null_values=None):
        if numeric_strategy not in NUMERIC_STRATEGIES:
            raise ValueError(f"numeric_strategy phải là một trong {NUMERIC_STRATEGIES}")
        self.numeric_strategy = numeric_strategy
        self.categorical_fill = categorical_fill
        self.null_values = list(null_values) if null_values is not None else []
        self.fill_values_ = None

    def _mark_nulls(self, df_input):
        df = df_input.copy()
        if self.null_values:
            df = df.replace(self.null_values, np.nan)
            df = df.infer_objects()
        return df

    def fit(self, df_input):
        df = self._mark_nulls(df_input)
        self.fill_values_ = {}
        for column in df.columns:
            series = df[column]
            if pd.api.types.is_numeric_dtype(series):
                self.fill_values_[column] = getattr(series, self.numeric_strategy)()
            else:
                self.fill_values_[column] = self.categorical_fill
        return self

    def transform(self, df_input):
        if self.fill_values_ is None:
            raise RuntimeError("Hãy gọi fit() trước transform().")
        df = self._mark_nulls(df_input)
        for column, value in self.fill_values_.items():
            if column in df.columns:
                df[column] = df[column].fillna(value)
        return df

    def fit_transform(self, df_input):
        return self.fit(df_input).transform(df_input)


def clean(df_input, **kwargs):
    """Làm sạch DataFrame trong một lệnh."""
    return AutoCleaner(**kwargs).fit_transform(df_input)
