PLUGIN_INFO = {
    "name": "Text Tools",
    "version": "1.0",
    "author": "you",
    "description": "Counts words and characters in a sentence",
}


def run():
    print("\nText Tools Plugin")
    text = input("Enter some text: ")

    words = text.split()
    chars = len(text)

    print(f"Word count: {len(words)}")
    print(f"Character count: {chars}")
    print(f"Uppercase version: {text.upper()}")