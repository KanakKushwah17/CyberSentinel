import urllib.request
import urllib.parse
import socket
import time


def website_analyzer():

    print("\n" + "=" * 50)
    print("        WEBSITE ANALYZER")
    print("=" * 50)

    while True:

        url = input("Enter Website URL: ")

        try:
            start = time.time()

            response = urllib.request.urlopen(url)

            end = time.time()

            break

        except:
            print("\n❌ URL is wrong. Please give correct URL.\n")

    response_time = round(end - start, 3)

    hostname = urllib.parse.urlparse(url).hostname

    ip = socket.gethostbyname(hostname)

    print("\nWebsite Analysis Report")
    print("-" * 40)
    print("Website      :", url)
    print("Hostname     :", hostname)
    print("IP Address   :", ip)
    print("Status Code  :", response.status)
    print("Response Time:", response_time, "seconds")

    if url.startswith("https://"):
        print("Protocol     : HTTPS ✅")
    else:
        print("Protocol     : HTTP ⚠")


