import json
import sys

from commands import HELP, handle


def send(message: dict) -> None:
    print(json.dumps(message), flush=True)


def main() -> None:
    send({"text": HELP, "sources": []})
    for line in sys.stdin:
        text = json.loads(line)
        try:
            send(handle(text))
        except Exception as error:
            send({"text": f"Error: {error}", "sources": []})


if __name__ == "__main__":
    main()
