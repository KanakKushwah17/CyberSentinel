import os
import time

def file_analyzer():

    print("\n=========================================")
    print("          FILE ANALYZER")
    print("=")

    path = input("Enter File Path: ")

    if os.path.exists(path):

        print("\nFile Analysis Report")
        print("-" * 40)

        print("File Name        :", os.path.basename(path))
        print("File Size        :", os.path.getsize(path), "Bytes")
        print("File Extension   :", os.path.splitext(path)[1])

        print("Created On       :", time.ctime(os.path.getctime(path)))
        print("Last Modified    :", time.ctime(os.path.getmtime(path)))
        print("Last Accessed    :", time.ctime(os.path.getatime(path)))

    else:
        print("File Not Found!")
