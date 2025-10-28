def prompt_guess() -> str:
    return input("הכנס אות לבדיקה:")

def print_status(state: dict) -> None:
    print(f"מצב המילה:{state["display"]}\nניסיונות ניחוש: {state["guessed"]}\nניסיונות שנותרו:{state["max_triens"] - state["wrong_guesses"]}")

def print_result(state: dict) -> None:
        if "_" in state["display"][0]:
            print("😭😭😭\ngame over")
        else:
            print("🎉🎉🎉\nניצחת !")





