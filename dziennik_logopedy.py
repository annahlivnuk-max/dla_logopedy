import json
import os

class Dziennik_logopedy:
    def __init__(self, imie, wiek, poprawne_dzwienki=None, niepoprawne_dzwienki= None, wymieszane=None):
        self.imie = imie
        self.wiek = wiek
        self.correct = poprawne_dzwienki if poprawne_dzwienki is not None else []
        self.incorrect = niepoprawne_dzwienki if  niepoprawne_dzwienki is not None else []
        self.wymieszane = wymieszane if wymieszane is not None else []

    def to_dikt(self):
        return{"name": self.imie,
               "wiek" : self.wiek,
               "poprawne": self.correct,
               "niepoprawne": self.incorrect,
               "wymieszane": self.wymieszane}

    @classmethod
    def from_dict(cls, data):
         return cls( data["name"],
                     data["wiek"],
                     data["poprawne"],
                     data["niepoprawne"],
                     data["wymieszane"])

class LogopedApp:
    def __init__(self, filename="dzieci_diagnostowane.json"):
        self.filename = filename
        self.children = []
        self.load_data()

    def add_child(self, imie, wiek):
        new_child = Child(imie, wiek)
        self.children.append(new_child)
        self.save_data()
        print(f" Дитину {imie} ({wiek} р.) успішно додано!")

    def run_diagnostics(self, imie):
        child = self.find_child(imie)
        if not child:
            print(" Дитину з таким ім'ям не знайдено.")
            return
        print(f"\n--- Діагностика звуків для: {child.imie} ({child.wiek} років) ---")
        print("Вводьте звуки через кому (наприклад: р, л, с)")

        correct = input("1. Які звуки вимовляє ПРАВИЛЬНО?: ").strip()
        incorrect = input("2. Які звуки вимовляє НЕПРАВИЛЬНО (відсутні/спотворені)?: ").strip()
        mixed = input("3. Які звуки ЗМІШУЄ (замінює один на інший)?: ").strip()
        child.correct_sounds = [s.strip() for s in correct.split(",") if s.strip()]
        child.incorrect_sounds = [s.strip() for s in incorrect.split(",") if s.strip()]
        child.mixed_sounds = [s.strip() for s in mixed.split(",") if s.strip()]
        self.save_data()
        print(f" Діагностику для {child.imie} збережено!")

