import pandas as pd
import matplotlib.pyplot as plt


def printData(data, __max_rows__=10):
    if data.empty:
        print("No data to display.")
    else:
        print(data.to_string(index=False, max_rows=__max_rows__))
        print(f"Total rows: {len(data)}")
        print(f"Columns: {', '.join(data.columns)}")
