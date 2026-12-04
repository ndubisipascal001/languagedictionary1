import os
import runpy
import subprocess  # new
import sys  # new
import tkinter as tk  # new
from tkinter import ttk  # new

folder = os.path.dirname(__file__)

languages = {
    "1": ("Hausa", "Hausa.py"),
    "2": ("Tarok", "Tarok.py"),
    "3": ("Yoruba", "yoruba.py"),
    "4": ("Ogoni", "ogoni.py"),
    "5": ("Dictionary 2", "dictionary2.py")
}

def gui():  # new
    def translate():
        file = languages[[k for k, v in languages.items() if v[0] == lang.get()][0]][1]
        out = subprocess.run([sys.executable, os.path.join(folder, file)],
                             input=entry.get() + "\n", capture_output=True,
                             text=True, timeout=5).stdout
        result.config(text=out.strip())

    root = tk.Tk()
    root.title("Translator")
    lang = ttk.Combobox(root, values=[v[0] for v in languages.values()], state="readonly")
    lang.current(0)
    entry = tk.Entry(root)
    result = tk.Label(root, font=("Arial", 12))
    lang.pack(padx=20, pady=5)
    entry.pack(padx=20, pady=5)
    tk.Button(root, text="Translate", command=translate).pack(pady=5)
    result.pack(pady=10)
    root.mainloop()

while True:
    print("\n=== Language Translator ===")

    for key, value in languages.items():
        print(key + ". " + value[0])

    print("6. GUI version")  # new
    print("0. Exit")

    choice = input("Pick a language: ")

    if choice == "0":
        print("Goodbye!")
        break

    elif choice == "6":  # new
        gui()

    elif choice in languages:
        file = languages[choice][1]
        runpy.run_path(os.path.join(folder, file))

    else:
        print("Invalid choice, try again.")
