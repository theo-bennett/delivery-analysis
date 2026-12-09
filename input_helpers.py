"""Input helpers that keep asking until the user types something valid.

This is input validation: bad input never reaches the rest of the program.
"""


def ask_menu_choice(prompt, valid_choices):
    """Keep asking until the user types one of the valid choices; return it."""
    # while True repeats forever; "return" leaves as soon as the answer is valid.
    while True:
        # .strip() removes accidental spaces before or after the answer.
        answer = input(prompt).strip()
        if answer in valid_choices:
            return answer
        print("Sorry, please enter one of:", ", ".join(valid_choices))


def ask_int(prompt, minimum, maximum):
    """Keep asking until the user types a whole number in the range; return it."""
    while True:
        answer = input(prompt).strip()

        # int("abc") raises ValueError; catch it and ask again instead of crashing.
        try:
            number = int(answer)
        except ValueError:
            print("Please enter a whole number.")
            continue  # back to the top of the loop

        # A valid number can still be outside the menu's range.
        if number < minimum or number > maximum:
            print("Please enter a number from", minimum, "to", maximum)
        else:
            return number
