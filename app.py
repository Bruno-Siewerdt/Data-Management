import pandas as pd
import numpy as np
import os
import util

running = True
fileName = ""
df = []

while running:
    command = input(fileName + " >>>>> ").strip()#.lower()
    params = ""
    if " " in command:  # Split command and parameters
        params = command[command.index(" ")+1:].strip()
        command = command[:command.index(" ")].strip()

    match command:
        case "open":
            if params == "":
                params = input("Enter the file name (without .csv): ").strip()
            if (os.path.exists("./data/" + params + ".csv")):
                fileName = params
                df = pd.read_csv("./data/" + params + ".csv")
            else:
                answer = ""
                while answer != "y" and answer != "n":
                    answer = input("File does not exist. Create new file? (y/n): ").strip().lower()
                if answer == "y":
                    file = open("./data/" + params + '.csv', 'w')
                    file.write('header1\n')
                    file.close()
                    print(f"File {params}.csv created.")
                    fileName = params
                    df = pd.read_csv("./data/" + params + ".csv")

        case "print":
            if fileName == "":
                print("\033[93mNo file opened.\033[00m")
            else:
                if ("where" in params):
                    condition = params[params.index("where") + 6:].strip()
                    if condition == "":
                        print("\033[93mNo condition provided.\033[00m")
                    else:
                        try:
                            filtered_df = df.query(condition)
                            util.printData(filtered_df)
                        except Exception as e:
                            print(f"\033[93mError in filtering data: {e}")
                            print("Remember the values are case-sensitive and String shoud be used between ''.\033[00m")
                else:
                    util.printData(pd.DataFrame(df))

        case "printall":
            if fileName == "":
                print("No file opened.")
            else:
                if ("where" in params):
                    condition = params[params.index("where") + 6:].strip()
                    if condition == "":
                        print("\033[93mNo condition provided.\033[00m")
                    else:
                        try:
                            filtered_df = df.query(condition)
                            util.printData(filtered_df, __max_rows__=None)
                        except Exception as e:
                            print(f"\033[93mError in filtering data: {e}")
                            print("Remember the values are case-sensitive and String shoud be used between ''.\033[00m")
                else:
                    util.printData(pd.DataFrame(df), __max_rows__=None)

        case "plot":
            if fileName == "":
                print("\033[93mNo file opened.\033[00m")
            else:
                col1 = ""
                col2 = ""
                if " " not in params:
                    print("\033[93mNo variables provided.\033[00m")
                else:
                    col1 = params[:params.index(" ")]
                    params = params[params.index(" ")+1:].strip()
                    if " " in params:
                        col2 = params[:params.index(" ")]
                        params = params[params.index(" ")+1:].strip()
                    else:
                        col2 = params.strip()

                type = "line"  # Default plot type
                if "type" in params and "=" in params:
                    type = params[params.index("=") + 1:].strip()

                if col2 != "":
                    util.plotData(pd.DataFrame(df), col1, col2, type)
                else:
                    print("\033[93mNo second variable provided.\033[00m")
        
        case "create":
            if params == "":
                params = input("Enter the file name (without .csv): ").strip()
            if (os.path.exists("./data/" + params + ".csv")):
                print("\033[93mFile already exists.\033[00m")
            else:
                file = open("./data/" + params + '.csv', 'w')
                file.write('header1\n')
                file.close()
                print(f"File {params}.csv created.")

        case "close":
            fileName = ""
            df = []

        case "break":
            break

