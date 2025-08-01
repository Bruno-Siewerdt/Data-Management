import pandas as pd
import numpy as np
import os
import util

running = True
fileName = ""
df = []

while running:
    command = input(fileName + " >>>>> ").strip().lower()
    params = ""
    if " " in command:
        params = command[command.index(" ")+1:]
        command = command[:command.index(" ")]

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
                    open("./data/" + params + '.csv', 'w').close()
                    fileName = params
                    df = pd.read_csv("./data/" + params + ".csv")

        case "print":
            if fileName == "":
                print("No file opened.")
            else:
                util.printData(pd.DataFrame(df))

        case "printall":
            if fileName == "":
                print("No file opened.")
            else:
                util.printData(pd.DataFrame(df), __max_rows__=None)
        
        case "create":
            if params == "":
                params = input("Enter the file name (without .csv): ").strip()
            open("./data/" + params + '.csv', 'w').close()

        case "break":
            break

