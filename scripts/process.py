import csv
from pathlib import Path

from date_utils import parse_shiller_date


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_XLS = BASE_DIR / "archive" / "shiller.xls"
OUTPUT_CSV = BASE_DIR / "data" / "data.csv"
FIRST_MONTH = "1871-01-01"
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
    (recent dividends and earnings, CAPE before 1881). Keep those blank.
    Any other text is unexpected and raises ValueError."""
    if value in ("", None) or (isinstance(value, str) and value.strip().upper() in ("", "NA", "N/A")):
        return None
    try:
        return float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Non-numeric value {value!r}") from exc


def _round(value, digits: int = 2):
    return None if value is None else round(value, digits)


# Header row of the "Data" sheet: the columns this script reads, by index.
EXPECTED_COLUMNS = {
    0: "Date",
    1: "P",
    2: "D",
    3: "E",
    4: "CPI",
    6: "Rate GS10",
    7: "Price",
    8: "Dividend",
    10: "Earnings",
}


def _check_layout(sheet) -> None:
    header = [str(sheet.cell_value(7, i)).strip() for i in range(sheet.ncols)]
    print(f"Header row: {header}")
    for idx, name in EXPECTED_COLUMNS.items():
        if header[idx] != name:
            raise SystemExit(f"Unexpected Shiller layout: column {idx} is {header[idx]!r}, expected {name!r}")
    if "CAPE" not in header[12].upper():
        raise SystemExit(f"Unexpected Shiller layout: column 12 is {header[12]!r}, expected CAPE")


def _next_month(date_str: str) -> str:
    year, month = int(date_str[:4]), int(date_str[5:7])
    year, month = (year + 1, 1) if month == 12 else (year, month + 1)
    return f"{year:04d}-{month:02d}-01"


def check_series(rows, previous=None) -> None:
    """Fail if months are missing or out of order, or if the series got shorter
    than the previous build (`previous` is (row_count, last_date) or None)."""
    if not rows:
        raise SystemExit("No rows parsed from the Shiller workbook")
    if rows[0]["Date"] != FIRST_MONTH:
        raise SystemExit(f"Series starts at {rows[0]['Date']}, expected {FIRST_MONTH}")
    for prev, row in zip(rows, rows[1:]):
        if row["Date"] != _next_month(prev["Date"]):
            raise SystemExit(f"Months not contiguous: {prev['Date']} is followed by {row['Date']}")
    if previous:
        prev_count, prev_last = previous
        if len(rows) < prev_count or rows[-1]["Date"] < prev_last:
            raise SystemExit(
                f"New series ({len(rows)} rows, to {rows[-1]['Date']}) is shorter than "
                f"the existing data ({prev_count} rows, to {prev_last})"
            )


def _previous_build():
    if not OUTPUT_CSV.exists():
        return None
    with OUTPUT_CSV.open(newline="", encoding="utf-8") as f:
        dates = [r["Date"] for r in csv.DictReader(f)]
    return (len(dates), dates[-1]) if dates else None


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
            continue  # blank or footnote row

        def cell(col, digits=None):
            try:
                value = _to_float(sheet.cell_value(row_idx, col))
            except ValueError as exc:
                raise SystemExit(f"{date_str}, column {col}: {exc}") from exc
            return value if digits is None else _round(value, digits)

        if cell(1) is None:
            continue  # month listed without a price yet; check_series catches gaps

        rows.append(
            {
                "Date": date_str,
                "SP500": cell(1),
                "Dividend": cell(2),
                "Earnings": cell(3),
                "Consumer Price Index": cell(4, 2),
                "Long Interest Rate": cell(6, 2),
                "Real Price": cell(7, 2),
                "Real Dividend": cell(8, 2),
                "Real Earnings": cell(10, 2),
                "PE10": cell(12, 2),
            }
        )

    check_series(rows, _previous_build())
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
