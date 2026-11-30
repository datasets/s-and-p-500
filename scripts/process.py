import csv
from pathlib import Path

from date_utils import parse_shiller_date


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_XLS = BASE_DIR / "archive" / "shiller.xls"
OUTPUT_CSV = BASE_DIR / "data" / "data.csv"
OUTPUT_HEADER = [
    "Date",
    "SP500",
    "Dividend",
    "Earnings",
    "Consumer Price Index",
    "Long Interest Rate",
    "Real Price",
    "Real Dividend",
    "Real Earnings",
    "PE10",
]


def _try_parse_shiller_date(value) -> str | None:
    try:
        return parse_shiller_date(value)
    except ValueError:
        return None


def _to_float(value) -> float | None:
    """Shiller leaves cells empty or "NA" where a value is not known yet
    (recent dividends and earnings, CAPE before 1881). Keep those blank."""
    if value in ("", None) or (isinstance(value, str) and value.strip().upper() in ("NA", "N/A")):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _round(value, digits: int = 2):
    return None if value is None else round(value, digits)


# Header row of the "Data" sheet: the columns this script reads, by index.
EXPECTED_COLUMNS = {0: "Date", 1: "P", 2: "D", 3: "E", 4: "CPI"}


def _check_layout(sheet) -> None:
    header = [str(sheet.cell_value(7, i)).strip() for i in range(sheet.ncols)]
    print(f"Header row: {header}")
    for idx, name in EXPECTED_COLUMNS.items():
        if header[idx] != name:
            raise SystemExit(f"Unexpected Shiller layout: column {idx} is {header[idx]!r}, expected {name!r}")
    if "CAPE" not in header[12].upper():
        raise SystemExit(f"Unexpected Shiller layout: column 12 is {header[12]!r}, expected CAPE")


def process() -> None:
    print("Loading data...")
    import xlrd

    workbook = xlrd.open_workbook(INPUT_XLS.as_posix())
    sheet = workbook.sheet_by_name("Data")
    _check_layout(sheet)
    rows = []

    # Header starts on row 8 in the workbook (1-indexed); data starts on row 9.
    for row_idx in range(8, sheet.nrows):
        date_str = _try_parse_shiller_date(sheet.cell_value(row_idx, 0))
        if date_str is None:
            continue

        if _to_float(sheet.cell_value(row_idx, 1)) is None:
            continue  # month listed without a price yet

        rows.append(
            {
                "Date": date_str,
                "SP500": _to_float(sheet.cell_value(row_idx, 1)),
                "Dividend": _to_float(sheet.cell_value(row_idx, 2)),
                "Earnings": _to_float(sheet.cell_value(row_idx, 3)),
                "Consumer Price Index": _round(_to_float(sheet.cell_value(row_idx, 4)), 2),
                "Long Interest Rate": _round(_to_float(sheet.cell_value(row_idx, 6)), 2),
                "Real Price": _round(_to_float(sheet.cell_value(row_idx, 7)), 2),
                "Real Dividend": _round(_to_float(sheet.cell_value(row_idx, 8)), 2),
                "Real Earnings": _round(_to_float(sheet.cell_value(row_idx, 10)), 2),
                "PE10": _round(_to_float(sheet.cell_value(row_idx, 12)), 2),
            }
        )

    print(f"Shape of the data: ({len(rows)}, {len(OUTPUT_HEADER)}); {rows[0]['Date']} to {rows[-1]['Date']}")
    print("Saving data...")
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print("Data saved successfully")


if __name__ == "__main__":
    process()
