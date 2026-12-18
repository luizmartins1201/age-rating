#=====================
#Classifying athletes
#=====================

from datetime import date

GREEN = '\033[32m'
RESET = '\033[0m'


def main():
    print('=' * 35)
    print(f'{GREEN}Welcome to the Classifying Athletes!{RESET}')
    print('=' * 35)

    year = int(input('Year of birth: '))
    age = date.today().year - year

    if age <= 3:
        category = 'Too young'
    elif age <= 7:
        category = 'Pre-junior'
    elif age <= 11:
        category = 'Junior'
    elif age <= 15:
        category = 'Children'
    elif age <= 17:
        category = 'Youth'
    elif age <= 29:
        category = 'Adult'
    else:
        category = 'Master'

    print(f'The athlete is {age} years old.')
    print(f'Classification: {category}')

    print('=' * 35)
    print(f'{GREEN}With your qualification in hand, prepare for the fight - good luck. Oss.{RESET}')
    print('=' * 35)


if __name__ == '__main__':
    main()