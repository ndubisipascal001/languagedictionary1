from tkinter import Button, Entry, Label, StringVar, Tk, ttk
import Hausa
import Igbo
import Tarok
import ogoni
import yoruba

LANGUAGES = {
    "Hausa": Hausa.hausa_dictionary,
    "Igbo": Igbo.igbo_dictionary,
    "Tarok": Tarok.tarok_dictionary,
    "Ogoni": ogoni.ogoni_language,
    "Yoruba": yoruba.yoruba_language,
}


def create_main_window():
    window = Tk()
    window.title("Language Dictionary")
    window.geometry("400x240")


    language = StringVar(window, "Select Language.")
    result = StringVar(window, "")
    Label(window, text="Choose a language", font=("Arial", 14)).pack(pady=15)
    ttk.Combobox(
        window,
        textvariable=language,
        values=list(LANGUAGES),
        state="readonly",
        width=30,
    ).pack(pady=5)

    word_entry = Entry(window, width=35)
    word_entry.pack(pady=10)

    def translate():
        word = word_entry.get().lower().strip()
        dictionary = LANGUAGES[language.get()]
        normalized_dictionary = {
            english_word.lower().strip(): translated_word
            for english_word, translated_word in dictionary.items()
        }

        if word in normalized_dictionary:
            result.set(normalized_dictionary[word])
            return

        for english_word, translated_word in dictionary.items():
            if translated_word.lower().strip() == word:
                result.set(english_word)
                return

        result.set("Word not found")

    Button(window, text="Translate", command=translate, width=20).pack(pady=5)
    Label(window, textvariable=result, font=("Arial", 12), wraplength=350).pack(pady=10)
    word_entry.bind("<Return>", lambda event: translate())
    return window


if __name__ == "__main__":
    create_main_window().mainloop()
