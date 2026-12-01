import argparse
import csv
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from datetime import datetime


def check_website(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    request = Request(
        url,
        headers={"User-Agent": "WebsiteStatusMonitor/1.0"}
    )

    start_time = time.perf_counter()

    try:
        with urlopen(request, timeout=10) as response:
            status_code = response.status
            response_time = (time.perf_counter() - start_time) * 1000

            return {
                "url": url,
                "status": "ONLINE",
                "status_code": status_code,
                "response_time": round(response_time, 2),
                "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

    except HTTPError as error:
        response_time = (time.perf_counter() - start_time) * 1000

        return {
            "url": url,
            "status": "ONLINE",
            "status_code": error.code,
            "response_time": round(response_time, 2),
            "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    except (URLError, TimeoutError, OSError):
        response_time = (time.perf_counter() - start_time) * 1000

        return {
            "url": url,
            "status": "OFFLINE",
            "status_code": "N/A",
            "response_time": round(response_time, 2),
            "checked_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }


def display_results(results):
    print("\n" + "=" * 75)
    print("                  WEBSITE STATUS MONITOR")
    print("=" * 75)

    for result in results:
        print(f"\nWebsite       : {result['url']}")
        print(f"Status        : {result['status']}")
        print(f"Status Code   : {result['status_code']}")
        print(f"Response Time : {result['response_time']} ms")
        print(f"Checked At    : {result['checked_at']}")

    online = sum(r["status"] == "ONLINE" for r in results)
    offline = sum(r["status"] == "OFFLINE" for r in results)

    print("\n" + "-" * 75)
    print(f"Total Websites : {len(results)}")
    print(f"Online        : {online}")
    print(f"Offline       : {offline}")
    print("=" * 75)


def save_report(results, filename):
    fields = [
        "url",
        "status",
        "status_code",
        "response_time",
        "checked_at"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    print(f"\nReport saved to: {filename}")


def main():
    parser = argparse.ArgumentParser(
        description="Monitor website availability and response times."
    )

    parser.add_argument(
        "websites",
        nargs="+",
        help="Website URLs to check"
    )

    parser.add_argument(
        "-o",
        "--output",
        default="website_report.csv",
        help="CSV report filename"
    )

    args = parser.parse_args()

    results = []

    print("Checking websites...")

    for website in args.websites:
        results.append(check_website(website))

    display_results(results)
    save_report(results, args.output)


if __name__ == "__main__":
    main()