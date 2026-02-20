class NotEnoughMoneyError(Exception):
    pass

def validate_name(name):
    if not name.strip():
        raise ValueError("Имя не может быть пустым")
    return name


def validate_age(age):
    if not age.isdigit():
        raise ValueError("Возраст должен быть числом")

    age = int(age)

    if age < 12:
        raise ValueError("Слишком маленький возраст")

    return age


def validate_tickets(count):
    if not count.isdigit():
        raise ValueError("Некорректное количество билетов")

    count = int(count)

    if count <= 0 or count > 5:
        raise ValueError("Некорректное количество билетов")

    return count

def validate_budget(budget):
    if not budget.isdigit():
        raise ValueError("Некорректный бюджет")

    budget = int(budget)

    if budget <= 0:
        raise ValueError("Некорректный бюджет")

    return budget


def calculate_total(count):
    price = 500
    return count * price


try:
    name = validate_name(input('Введите имя: '))
    age = validate_age(input('Введите возраст: '))
    tickets = validate_tickets(input('Введите количество билетов: '))
    budget = validate_budget(input('Введите сумму денег: '))

    total = calculate_total(tickets)

    if budget < total:
        raise NotEnoughMoneyError('Недостаточно денег для покупки билетов')

    print("\nБронирование успешно!")
    print(f"Имя: {name}")
    print(f"Возраст: {age}")
    print(f"Количество билетов: {tickets}")
    print(f"Итоговая стоимость: {total}")
    print(f"Сдача: {budget - total}")

except ValueError as e:
    print("Ошибка", e)

except NotEnoughMoneyError as e:
    print("Ошибка оплаты", e)

except Exception as e:
    print("Неизвестная ошибка", e)