import os


def file_analyzer():

    print("==========================================")
    print("          FILE ANALYZER")
    print("==========================================")

    path = input("Enter File Path: ")

    if os.path.exists(path):

        print("\nFile Analysis Report")
        print("-" * 40)

        print("File Name      :", os.path.basename(path))
        print("File Size      :", os.path.getsize(path), "Bytes")
        print("Path           :", os.path.abspath(path))

    else:
        print("File Not Found!")
