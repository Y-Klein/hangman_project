from hangman.words import *
from hangman.game import *
from hangman.io import *
from data.words import *
def play(words: list[str] = wordss, max_tries: int = 10) -> None:
    state = init_state(choose_secret_word(words),max_tries)
    print(state["display"])
    while not is_lost(state) and not is_won(state):
        ch = prompt_guess()
        if validate_guess(ch,set(state["guessed"]))[0]:
            state["guessed"].add(ch)
            if apply_guess(state,ch):
                print("נכון מאוד!")
                state["display"] = render_display(state)
            else:
                print("לא בדיוק")
                state["wrong_guesses"] += 1
            print_status(state)

        else:
            print("לא תקין")
    print_result(state)
    print(render_summary(state))


if __name__ == "__main__":
    play()
