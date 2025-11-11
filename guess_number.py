from random import randint

number = randint(1, 100)
print('Угадайте число от 1 до 100')


def main():  # 1
    # 123
    count = 0
    while True:
        guess = int(input('Введите число: '))
        count += 1
        if guess < number:
            print(f'Загаданное число больше, чем {guess}')
        elif guess > number:
            print(f'Загаданное число меньше, чем {guess}')
        else:
            print(f'Верно! Загадано число {guess}. Угадано за {count} попыток')
            break


main()
