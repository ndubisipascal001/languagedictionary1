import os
import runpy

folder = os.path.dirname(__file__)

languages = {
    "1": ("Hausa", "Hausa.py"),
    "2": ("Tarok", "Tarok.py"),
    "3": ("Yoruba", "yoruba.py"),
    "4": ("Ogoni", "ogoni.py"),
    "5": ("Dictionary 2", "dictionary2.py")
}

while True:
    print("\n=== Language Translator ===")

    for key, value in languages.items():
        print(key + ". " + value[0])

    print("0. Exit")

    choice = input("Pick a language: ")

    if choice == "0":
        print("Goodbye!")
        break

    elif choice in languages:
        file = languages[choice][1]
        runpy.run_path(os.path.join(folder, file))

    else:
        print("Invalid choice, try again.")
