import ipaddress


def ip_analyzer():

    print("\n" + "=" * 50)
    print("          IP ANALYZER")
    print("=" * 50)

    ip = input("Enter IP Address: ")

    try:

        address = ipaddress.ip_address(ip)

        print("\nIP Analysis Report")
        print("-" * 40)
        print("IP Address :", address)

        if address.is_private:
            print("Type       : Private IP")
        else:
            print("Type       : Public IP")

    except:
        print("Invalid IP Address!")

