"""
Helper functions for asking the user for input safely.

Users can type anything, including typos. These functions keep asking
until the answer is valid, so the rest of the program can trust it
and never crashes because of bad input.
"""


def ask_menu_choice(prompt, valid_choices):
    """Keep asking until the user types one of the valid choices."""
    # "while True" repeats forever; "return" ends the function (and the
    # loop) as soon as we get a good answer.
    while True:
        # .strip() removes spaces the user may have typed by accident.
        answer = input(prompt).strip()
        if answer in valid_choices:
            return answer
        print("Sorry, please enter one of:", ", ".join(valid_choices))


def ask_int(prompt, minimum, maximum):
    """Keep asking until the user types a whole number in the range."""
    while True:
        answer = input(prompt).strip()

        # int("abc") would crash the program with a ValueError.
        # "try/except" catches that error so we can ask again instead.
        try:
            number = int(answer)
        except ValueError:
            print("Please enter a whole number.")
            continue  # go back to the top of the loop and ask again

        # It is a number, but is it one of the options?
        if number < minimum or number > maximum:
            print("Please enter a number from", minimum, "to", maximum)
        else:
            return number
