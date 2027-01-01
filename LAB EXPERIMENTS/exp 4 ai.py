
from itertools import permutations

letters = "SENDMORY"

def solve_crypt():
    for digits in permutations(range(10), 8):

        values = dict(zip(letters, digits))

        if values['S'] == 0 or values['M'] == 0:
            continue

        SEND = (values['S'] * 1000 +
                values['E'] * 100 +
                values['N'] * 10 +
                values['D'])

        MORE = (values['M'] * 1000 +
                values['O'] * 100 +
                values['R'] * 10 +
                values['E'])

        MONEY = (values['M'] * 10000 +
                 values['O'] * 1000 +
                 values['N'] * 100 +
                 values['E'] * 10 +
                 values['Y'])

        if SEND + MORE == MONEY:
            print("Solution Found!")
            print("SEND =", SEND)
            print("MORE =", MORE)
            print("MONEY =", MONEY)

            print("\nLetter to Digit Mapping:")
            for letter in letters:
                print(letter, "=", values[letter])

            return

    print("No solution found!")

solve_crypt()
