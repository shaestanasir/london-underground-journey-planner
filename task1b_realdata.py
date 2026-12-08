# Application with London Underground Data


import pandas as pd
import os
from chained_hashtable import ChainedHashTable  # ensuring that filename matches my file

def load_unique_stations_from_excel(excel_path):
    """
    Load station names from an Excel file. This function reads all sheets and all cells,
    extracts string-like values, strips whitespace, and returns a sorted unique list.
    """
    if not os.path.exists(excel_path):
        raise FileNotFoundError(f"Excel file not found at: {excel_path}")

    # this reads every sheet into a list of DataFrames
    xls = pd.ExcelFile(excel_path)
    all_values = []
    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name, header=None, dtype=str)
        # this flattens all non-null cells to strings and strip whitespace
        for col in df.columns:
            col_vals = df[col].dropna().astype(str).str.strip().tolist()
            all_values.extend(col_vals)

    # this filters out obviously non-station tokens
    # Keeping entries that are non-empty and contain at least one letter
    filtered = [v for v in all_values if v and any(c.isalpha() for c in v)]
    unique = sorted(set(filtered), key=lambda s: s.lower())
    return unique

def populate_table_with_stations(stations_list, m=None):
    """Populate the CLRS ChainedHashTable with all station names (assume operational)."""
    if m is None:
        m = max(2 * len(stations_list) + 1, 7)  # choosing a reasonable table size
    table = ChainedHashTable(m=m, hash_func=hash)
    for s in stations_list:
        table.insert(s)
    return table

def membership_test_print(table, station_name):
    found = table.search(station_name)
    # Printing both the input that was tested and the result so screenshot shows both
    if found:
        print(f"INPUT: '{station_name}'  ->  OUTPUT: Operational")
    else:
        print(f"INPUT: '{station_name}'  ->  OUTPUT: Not Found")

if __name__ == "__main__":
    excel_file = "London Underground Data.xlsx"   # this changes path if needed
    print("Loading station names from Excel:", excel_file)
    stations = load_unique_stations_from_excel(excel_file)
    print(f"Total unique station strings found: {len(stations)}\n")

    # Showing a small sample to verify if i have parsed correctly
    print("Sample (first 12 unique station names):")
    for s in stations[:12]:
        print(" -", s)
    print("\nPopulating hash table (this may take a few seconds)...")

    table = populate_table_with_stations(stations)
    print("Done. Table populated.\n")

    # Performing membership tests as required
    print("=== Membership Tests (for screenshots) ===")
    # 1) a valid station expected to be found (e.g., Victoria)
    membership_test_print(table, "Victoria")

    # 2) a misspelled station expected NOT to be found (e.g., Paddinton)
    membership_test_print(table, "Paddinton")  # intentionally misspelled

    # 3) a fictional station definitely NOT in dataset
    membership_test_print(table, "MythicalTown")
