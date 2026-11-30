import pandas as pd
import pytest

from pydataclean import AutoCleaner, clean


def sample():
    return pd.DataFrame({"name": ["Alice", "Bob", None], "age": [25, None, 30]})


def test_numeric_filled_with_median_by_default():
    out = AutoCleaner().fit_transform(sample())
    assert out["age"].tolist() == [25.0, 27.5, 30.0]


def test_categorical_filled_with_constant():
    out = AutoCleaner().fit_transform(sample())
    assert out["name"].tolist() == ["Alice", "Bob", "Unknown"]


def test_mean_strategy_is_sensitive_to_outliers():
    df = pd.DataFrame({"x": [1, 2, 100, None]})
    assert AutoCleaner(numeric_strategy="median").fit_transform(df)["x"].iloc[3] == 2
    assert AutoCleaner(numeric_strategy="mean").fit_transform(df)["x"].iloc[3] == pytest.approx(34.333, 0.01)


def test_invalid_strategy():
    with pytest.raises(ValueError):
        AutoCleaner(numeric_strategy="mode")


def test_transform_before_fit():
    with pytest.raises(RuntimeError):
        AutoCleaner().transform(sample())


def test_clean_shortcut():
    assert clean(sample()).isna().sum().sum() == 0


def test_input_dataframe_is_not_modified():
    df = sample()
    AutoCleaner().fit_transform(df)
    assert df["age"].isna().sum() == 1


def test_custom_missing_values():
    df = pd.DataFrame({"city": ["Hanoi", "N/A", "?"], "score": [8, -999, 6]})
    out = AutoCleaner(missing_values=["N/A", "?", -999]).fit_transform(df)
    assert out["city"].tolist() == ["Hanoi", "Unknown", "Unknown"]
    assert out["score"].tolist() == [8.0, 7.0, 6.0]


def test_numeric_strings_are_converted():
    df = pd.DataFrame({"price": [" 10", "20 ", "", None]})
    out = AutoCleaner().fit_transform(df)
    assert pd.api.types.is_numeric_dtype(out["price"])
    assert out["price"].tolist() == [10.0, 20.0, 15.0, 15.0]


def test_convert_dtypes_can_be_disabled():
    df = pd.DataFrame({"code": ["01", "02", None]})
    out = AutoCleaner(convert_dtypes=False).fit_transform(df)
    assert out["code"].tolist() == ["01", "02", "Unknown"]


def test_report_counts_filled_cells():
    cleaner = AutoCleaner()
    cleaner.fit_transform(sample())
    assert cleaner.report_ == {"name": 1, "age": 1}


def test_all_null_numeric_column_is_left_untouched():
    df = pd.DataFrame({"x": [None, None]}, dtype="float64")
    out = AutoCleaner().fit_transform(df)
    assert out["x"].isna().all()


def test_df_input_is_deprecated_but_still_works():
    with pytest.warns(DeprecationWarning, match="data_frame"):
        out = AutoCleaner().fit_transform(df_input=sample())
    assert out.isna().sum().sum() == 0


def test_passing_both_names_is_an_error():
    with pytest.raises(TypeError), pytest.warns(DeprecationWarning):
        clean(sample(), df_input=sample())


def test_non_dataframe_is_rejected():
    with pytest.raises(TypeError):
        clean([1, 2, 3])


def test_numeric_null_marker_matches_its_string_form():
    df = pd.DataFrame({"score": ["8.5", "-999", "7.0"]})
    out = AutoCleaner(missing_values=[-999]).fit_transform(df)
    assert out["score"].tolist() == [8.5, 7.75, 7.0]


def test_string_dtype_columns_are_handled_like_object_columns():
    # pandas 3 lưu chuỗi ở StringDtype; dtype="string" tái hiện điều đó trên cả pandas 2.
    df = pd.DataFrame({"price": [" 10", "-999", None]}, dtype="string")
    out = AutoCleaner(missing_values=[-999]).fit_transform(df)
    assert pd.api.types.is_numeric_dtype(out["price"])
    assert out["price"].tolist() == [10.0, 10.0, 10.0]


def test_detect_outliers_flags_values_outside_iqr_fences():
    from pydataclean import detect_outliers

    df = pd.DataFrame({"salary": [10, 11, 12, 13, 500, None], "name": list("abcdef")})
    mask = detect_outliers(df)
    assert list(mask.columns) == ["salary"]
    assert mask["salary"].tolist() == [False, False, False, False, True, False]


def test_detect_outliers_factor_and_column_selection():
    from pydataclean import detect_outliers

    df = pd.DataFrame({"x": [1, 2, 3, 4, 8]})
    assert detect_outliers(df, columns=["x"], factor=1.5)["x"].sum() == 1
    assert detect_outliers(df, columns=["x"], factor=3)["x"].sum() == 0


def test_detect_outliers_rejects_bad_input():
    from pydataclean import detect_outliers

    with pytest.raises(TypeError):
        detect_outliers([1, 2, 3])
    with pytest.raises(ValueError):
        detect_outliers(pd.DataFrame({"x": [1]}), factor=0)
    with pytest.raises(TypeError):
        detect_outliers(pd.DataFrame({"name": ["a"]}), columns=["name"])
