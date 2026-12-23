
import urllib.request
import urllib.error
import csv
import time
from concurrent.futures import ThreadPoolExecutor

INPUT_FILE = "apis.txt"
OUTPUT_FILE = "api_health_report.csv"
TIMEOUT = 5


def check_endpoint(url):
    start_time = time.perf_counter()

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "HealthChecker/1.0"}
        )

        with urllib.request.urlopen(
            request, timeout=TIMEOUT
        ) as response:
            status = response.status

        result = "UP" if 200 <= status < 400 else "DOWN"

    except urllib.error.HTTPError as error:
        status = error.code
        result = "DOWN"

    except Exception:
        status = "ERROR"
        result = "DOWN"

    response_time = (
        time.perf_counter() - start_time
    ) * 1000

    return {
        "url": url,
        "status": status,
        "result": result,
        "response_time": round(response_time, 2)
    }


def main():
    with open(INPUT_FILE, "r") as file:
        urls = [
            line.strip()
            for line in file
            if line.strip()
        ]

    if not urls:
        print("No URLs found.")
        return

    print("API HEALTH CHECKER")
    print("-" * 50)

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(check_endpoint, urls))

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "url", "status", "result", "response_time"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    up_count = 0
    down_count = 0

    for item in results:
        print(
            f"{item['url']} | "
            f"{item['result']} | "
            f"{item['response_time']} ms"
        )

        if item["result"] == "UP":
            up_count += 1
        else:
            down_count += 1

    print("\nSUMMARY")
    print("Total endpoints:", len(results))
    print("UP:", up_count)
    print("DOWN:", down_count)
    print("Report saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
