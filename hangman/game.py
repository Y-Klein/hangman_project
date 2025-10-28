def init_state(secret:str,max_triens:int)-> dict:
    display = ["_" * len(secret)]
    guessed = set()
    wrong_guesses = 0
    return {"secret":secret,
            "display":display,
            "guessed":guessed,
            "wrong_guesses":wrong_guesses,
            "max_triens":max_triens -1
            }

def validate_guess(ch:str,guessed:set[str])->tuple[bool,str]:
    if ch not in guessed and ch.isalpha() and len(ch) == 1 and ch != "":
        return (True,ch)
    return (False,ch)

def apply_guess(state:dict,ch:str)-> bool:
    if ch in state["secret"]:
        return True
    else:
        return False

def is_won(state:dict)->bool:#אני צריך פונקציה שבודקת האם יש במילה את דנדר ויוציא כן אם יש אחד כזה
    if "_" not in str(state["display"]):
            return True
    return False

def is_lost(state: dict) -> bool:
    if state["wrong_guesses"] >= state["max_triens"]:
        return True
    else:
        return False

def render_display(state: dict) -> str:
    a = ""
    for i in state["secret"]:
        if i in state["guessed"]:
            a += i
        else:
            a += "_"
    return a

def render_summary(state: dict) -> str:
    return f"המילה היא {state["secret"]} \n האותיות שניחשת {state["guessed"]}"

