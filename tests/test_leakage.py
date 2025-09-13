import pandas as pd
from src.eval.leakage_checks import detect_duplicates, detect_train_test_leakage


def test_detect_duplicates():
    df = pd.DataFrame({
        "a": [1, 2, 2, 3],
        "b": ["x", "y", "y", "z"],
    })
    dups = detect_duplicates(df)
    # Rows with index 1 and 2 are duplicates on all columns
    assert len(dups) == 2


def test_detect_train_test_leakage():
    train = pd.DataFrame({"id": [1, 2, 3], "value": ["a", "b", "c"]})
    test = pd.DataFrame({"id": [3, 4], "value": ["c", "d"]})
    overlap = detect_train_test_leakage(train, test, subset=["id", "value"])
    assert len(overlap) == 1