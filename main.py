NUMBERS = {
    1: "One",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five"
}

def get_number():
    while True:
        try:
            number = int(input("Введите число от 1 по 5: "))
            if 1 <= number <= 5:
                return number
            print("Число вне диапазона. Попробуйте еще раз.")
        except ValueError:
            print("Необходимо ввести целое число. Попробуйте еще раз.")


def convert_number_to_text(number):
    return NUMBERS[number]


def main():
    number = get_number()
    converted_number = convert_number_to_text(number)
    print(f"Соответствующее слово: {converted_number}")

main()
