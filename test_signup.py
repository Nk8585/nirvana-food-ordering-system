import requests


def main():
    url = "http://127.0.0.1:5000/signup"

    data = {
        "name": "CLI Test",
        "email": "cli_test_user@example.com",
        "phone": "9998887776",
        "password": "test1234",
    }

    print("Sending POST to /signup...")
    resp = requests.post(url, data=data, allow_redirects=False, timeout=10)
    print("Status:", resp.status_code)
    print(
        "Headers:",
        {k: v for k, v in resp.headers.items() if k.lower() in {"location", "content-type"}},
    )
    print("Body snippet:", resp.text[:200].replace("\n", " "))


if __name__ == "__main__":
    main()

