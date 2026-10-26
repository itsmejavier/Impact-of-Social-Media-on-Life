"""Create a non-destructive, dashboard-ready copy of the source CSV.

The source file is always read from the project's CSV directory and is never
written to. The output is deterministic so this script can be rerun safely.
"""

from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
INPUT_PATH = PROJECT_DIR / "CSV" / "Social_media_impact_on_life.csv"
OUTPUT_PATH = PROJECT_DIR / "CSV" / "Social_media_impact_on_life_clean.csv"

AGE_BINS = [14, 17, 20, 23, 26]
AGE_LABELS = ["15-17", "18-20", "21-23", "24-26"]
USAGE_BINS = [0, 3, 5, 7, 10, float("inf")]
USAGE_LABELS = ["<3 hours", "3-<5 hours", "5-<7 hours", "7-<10 hours", "10+ hours"]
NUMERIC_COLUMNS = [
    "Age",
    "Daily_Usage_Hours",
    "Weekend_Extra_Hours",
    "Sleep_Duration_Hours",
    "Sleep_Quality_Score",
    "Perceived_Stress_Score",
    "Mental_Health_Index",
    "Academic_Performance_GPA",
]
DOMAIN_BOUNDS = {
    "Age": (0, 120),
    "Daily_Usage_Hours": (0, 24),
    "Weekend_Extra_Hours": (0, 168),
    "Sleep_Duration_Hours": (0, 24),
    "Sleep_Quality_Score": (1, 5),
    "Perceived_Stress_Score": (0, 40),
    "Mental_Health_Index": (0, 100),
    "Academic_Performance_GPA": (0, 4),
}


def count_missing_cells(frame: pd.DataFrame) -> int:
    """Return the total number of missing cells in a frame."""

    return int(frame.isna().sum().sum())


def prepare_data(source: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Apply only the cleaning and derived fields justified by the audit."""

    data = source.copy()
    changes = {
        "trimmed_string_cells": 0,
        "duplicate_rows_removed": 0,
        "invalid_domain_values_detected": 0,
        "new_columns": 0,
    }

    # Strip accidental whitespace without changing valid category labels.
    string_columns = data.select_dtypes(include=["object", "string"]).columns
    for column in string_columns:
        before = data[column].astype("string")
        after = before.str.strip()
        changes["trimmed_string_cells"] += int((before != after).fillna(False).sum())
        data[column] = after

    # Remove exact duplicate records only. The current source has none.
    before_rows = len(data)
    data = data.drop_duplicates().reset_index(drop=True)
    changes["duplicate_rows_removed"] = before_rows - len(data)

    # Coerce only columns that are already intended to be numeric. Fail fast
    # on unexpected text or impossible domain values instead of hiding them.
    for column in NUMERIC_COLUMNS:
        before = data[column].copy()
        converted = pd.to_numeric(before, errors="coerce")
        unexpected_text = before.notna() & converted.isna()
        if unexpected_text.any():
            raise ValueError(f"Non-numeric values found in {column}")
        data[column] = converted

        lower, upper = DOMAIN_BOUNDS[column]
        invalid_domain = converted.notna() & ((converted < lower) | (converted > upper))
        changes["invalid_domain_values_detected"] += int(invalid_domain.sum())
        if invalid_domain.any():
            raise ValueError(f"Domain-invalid values found in {column}")

    if data["Student_ID"].duplicated().any():
        raise ValueError("Duplicate Student_ID values found; no safe automatic repair was applied")

    # Keep missing outcome measurements as missing rather than fabricating
    # scores. The flags let dashboard queries report valid N explicitly.
    data["Perceived_Stress_Score_Is_Missing"] = data["Perceived_Stress_Score"].isna()
    data["Academic_Performance_GPA_Is_Missing"] = data["Academic_Performance_GPA"].isna()

    # These bands are presentation helpers, not replacements for raw values.
    data["Age_Group"] = pd.cut(
        data["Age"],
        bins=AGE_BINS,
        labels=AGE_LABELS,
        right=True,
        include_lowest=False,
    ).astype("string")
    data["Daily_Usage_Category"] = pd.cut(
        data["Daily_Usage_Hours"],
        bins=USAGE_BINS,
        labels=USAGE_LABELS,
        right=False,
        include_lowest=True,
    ).astype("string")
    changes["new_columns"] = 4

    return data, changes


def main() -> None:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(f"Source CSV not found: {INPUT_PATH}")

    source = pd.read_csv(INPUT_PATH)
    source_rows, source_columns = source.shape
    source_missing = count_missing_cells(source)
    source_duplicates = int(source.duplicated().sum())

    clean, changes = prepare_data(source)
    clean.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

    # Read the generated file back so verification covers the actual artifact.
    written = pd.read_csv(OUTPUT_PATH)
    if written.shape != clean.shape:
        raise RuntimeError("Generated CSV shape changed during write/read verification")
    if written["Student_ID"].duplicated().any():
        raise RuntimeError("Generated CSV contains duplicate Student_ID values")

    print("Preprocessing selesai.")
    print(f"Sumber        : {INPUT_PATH}")
    print(f"Output        : {OUTPUT_PATH}")
    print("Sebelum       : " f"{source_rows} baris x {source_columns} kolom")
    print("Sesudah       : " f"{written.shape[0]} baris x {written.shape[1]} kolom")
    print(f"Missing cells : {source_missing} -> {count_missing_cells(written)}")
    print(f"Duplikat baris: {source_duplicates} -> {int(written.duplicated().sum())}")
    print(f"Trim whitespace: {changes['trimmed_string_cells']} cell")
    print(f"Baris duplikat dihapus: {changes['duplicate_rows_removed']}")
    print(f"Nilai domain-invalid   : {changes['invalid_domain_values_detected']}")
    print("Kolom turunan          : Age_Group, Daily_Usage_Category,")
    print("                         Perceived_Stress_Score_Is_Missing,")
    print("                         Academic_Performance_GPA_Is_Missing")
    print("Catatan missing        : nilai asli dipertahankan sebagai missing; tidak diimputasi.")


if __name__ == "__main__":
    main()
