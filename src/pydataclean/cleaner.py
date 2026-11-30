"""AutoCleaner: tự động xử lý giá trị khuyết thiếu cho Pandas DataFrame."""

from __future__ import annotations

import pandas as pd

NUMERIC_STRATEGIES = ("mean", "median")


class AutoCleaner:
    """Học giá trị thay thế từ dữ liệu (fit) rồi điền vào chỗ khuyết (transform)."""

    def __init__(self, numeric_strategy="mean", categorical_fill="Unknown"):
        if numeric_strategy not in NUMERIC_STRATEGIES:
            raise ValueError(f"numeric_strategy phải là một trong {NUMERIC_STRATEGIES}")
        self.numeric_strategy = numeric_strategy
        self.categorical_fill = categorical_fill
        self.fill_values_ = None

    def fit(self, df_input):
        self.fill_values_ = {}
        for column in df_input.columns:
            series = df_input[column]
            if pd.api.types.is_numeric_dtype(series):
                self.fill_values_[column] = getattr(series, self.numeric_strategy)()
            else:
                self.fill_values_[column] = self.categorical_fill
        return self

    def transform(self, df_input):
        if self.fill_values_ is None:
            raise RuntimeError("Hãy gọi fit() trước transform().")
        for column, value in self.fill_values_.items():
            if column in df_input.columns:
                df_input[column] = df_input[column].fillna(value)
        return df_input

    def fit_transform(self, df_input):
        return self.fit(df_input).transform(df_input)


def clean(df_input, **kwargs):
    """Làm sạch DataFrame trong một lệnh."""
    return AutoCleaner(**kwargs).fit_transform(df_input)
