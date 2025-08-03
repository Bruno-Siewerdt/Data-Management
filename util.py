import pandas as pd
import matplotlib.pyplot as plt


def printData(data, __max_rows__=10):
    if data.empty:
        print("No data to display.")
    else:
        print(data.to_string(index=False, max_rows=__max_rows__))
        print(f"Total rows: {len(data)}")
        print(f"Columns: {', '.join(data.columns)}")


def plotData(data, col1, col2, type):
    if data.empty:
        print("No data to plot.")
    else:
        if col1 not in data.columns or col2 not in data.columns:
            print(f"\033[93mColumns '{col1}' or '{col2}' not found in the data.\033[00m")
            return
        
        print(type)
        
        if data[col1].dtype in ['int64', 'float64'] and data[col2].dtype in ['int64', 'float64']:
            data.sort_values(by=col1, inplace=True)
            if type not in ['line', 'bar', 'scatter', 'hist']:
                type = 'line'
            data.plot(x=col1, y=col2, kind=type)
        elif data[col1].dtype in ['int64', 'float64'] and data[col2].dtype == "object":
            if type not in ['bar', 'hist']:
                type = 'bar'
            data.plot(x=col2, y=col1, kind=type)
        elif data[col1].dtype == "object" and data[col2].dtype in ['int64', 'float64']:
            if type not in ['bar', 'hist']:
                type = 'bar'
            data.plot(x=col1, y=col2, kind=type)
        else:
            print("\033[93mAt least one axis must be numeric.\033[00m")
            return

        plt.title(f'{col1} vs {col2}')
        plt.xlabel(col1)
        plt.ylabel(col2)
        plt.show()
