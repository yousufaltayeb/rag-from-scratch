import readline

from commands import HELP, handle


def main() -> None:
    print("RAG from scratch")
    print(HELP)
    while True:
        print()
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if text == "":
            continue
        if text == "/quit" or text == "q":
            break

        result = handle(text)
        print(f"\n{result['text']}")
        if len(result["sources"]) > 0:
            print("\nRetrieved from:")
        for source in result["sources"]:
            print(f"  {source}")


if __name__ == "__main__":
    main()
