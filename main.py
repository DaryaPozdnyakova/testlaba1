from calculator import Calculator

if __name__ == "__main__":
    calc = Calculator()
    while True:
        print("\n--- Калькулятор ---")
        print("Операции: +, -, *, /, q (выход)")
        op = input("Выберите операцию: ")

        if op == 'q':
            break

        try:
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
        except ValueError:
            print("Ошибка: введите числовое значение!")
            continue

        try:
            if op == '+':
                print("Результат:", calc.add(a, b))
            elif op == '-':
                print("Результат:", calc.subtract(a, b))
            elif op == '*':
                print("Результат:", calc.multiply(a, b))
            elif op == '/':
                print("Результат:", calc.divide(a, b))
            else:
                print("Неизвестная операция!")
        except Exception as e:
            print("Ошибка:", e)