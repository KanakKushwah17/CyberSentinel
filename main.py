from cyber_modules import website
from cyber_modules import file
from cyber_modules import ip
from cyber_modules import password
from cyber_modules import report
from cyber_modules import history


def menu():
    while True:
        print("\n===========================================\n")
        print("        CYBERLENS")
        print(" Cyber Security Analysis Toolkit")
        print("\n===========================================\n")

        print("1. Website Analyzer")
        print("2. File Analyzer")
        print("3. IP Analyzer")
        print("4. Password Security")
        print("5. Generate Report")
        print("6. History")
        print("7. Exit")

        choice = int(input("\nEnter your choice: "))

        match choice:

            case 1:
                website.website_analyzer()

            case 2:
                file.file_analyzer()

            case 3:
                ip.ip_analyzer()

            case 4:
                password.password_security()

            case 5:
                report.generate_report()

            case 6:
                history.view_history()

            case 7:
                print("\nThank You For Using CyberLens.")
                break

            case _:
                print("\nInvalid Choice!")

menu()
