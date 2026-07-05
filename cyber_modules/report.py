from datetime import datetime
import os


def generate_report():

    print("\n==================================")
    print("        REPORT GENERATOR")
    print("==================================")

    name = input("Enter User Name: ")
    website = input("Enter Website: ")
    ip = input("Enter IP Address: ")
    password = input("Password Strength (Weak/Medium/Strong): ")

    # Project ke reports folder ka path
    folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
    file_path = os.path.join(folder, "report.txt")

    file = open(file_path, "w")

    file.write("========== CYBERLENS REPORT ==========\n")
    file.write(f"User Name : {name}\n")
    file.write(f"Website : {website}\n")
    file.write(f"IP Address : {ip}\n")
    file.write(f"Password Strength : {password}\n")
    file.write(f"Date : {datetime.now()}\n")

    file.close()

    print("\nReport Generated Successfully!")