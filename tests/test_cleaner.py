import pandas as pd
import pytest

from pydataclean import AutoCleaner, clean


def sample():
    return pd.DataFrame({"name": ["Alice", "Bob", None], "age": [25, None, 30]})


def test_numeric_filled_with_mean():
    out = AutoCleaner().fit_transform(sample())
    assert out["age"].tolist() == [25.0, 27.5, 30.0]


def test_categorical_filled_with_constant():
    out = AutoCleaner().fit_transform(sample())
    assert out["name"].tolist() == ["Alice", "Bob", "Unknown"]


def test_median_strategy():
    df = pd.DataFrame({"x": [1, 2, 100, None]})
    assert AutoCleaner(numeric_strategy="median").fit_transform(df)["x"].iloc[3] == 2


def test_invalid_strategy():
    with pytest.raises(ValueError):
        AutoCleaner(numeric_strategy="mode")


def test_transform_before_fit():
    with pytest.raises(RuntimeError):
        AutoCleaner().transform(sample())


def test_clean_shortcut():
    assert clean(sample()).isna().sum().sum() == 0
