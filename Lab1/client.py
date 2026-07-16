import argparse
import requests


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--host", required=True)
    parser.add_argument("--port", required=True)
    parser.add_argument("--text", required=True)

    args = parser.parse_args()

    url = f"http://{args.host}:{args.port}/moderate"

    try:
        print(f"Conectando a {url}")

        response = requests.post(
            url,
            json={"text": args.text},
            timeout=5
        )

        print("Status:", response.status_code)
        print("Respuesta:", response.text)

    except requests.exceptions.Timeout as e:
        print("Timeout:", e)

    except requests.exceptions.ConnectionError as e:
        print("ConnectionError:", e)

    except Exception as e:
        print(type(e).__name__, e)

if __name__ == "__main__":
    main()