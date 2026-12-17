""" def even(a, b):
    for i in range(a, b + 1):
        if i % 2 == 0:
            yield i
a = int(input("Введите начало диапазона: "))
b = int(input("Введите конец диапазона: "))
for num in even(a, b):
    print(num) """


""" inventory = {}

def add_item():
    name = input("Введите название товара: ")
    quantity = int(input("Введите количество: "))

    if name in inventory:
        inventory[name] += quantity
    else:
        inventory[name] = quantity

    print("Товар добавлен")

def remove_item():
    name = input("Введите название товара для удаления: ")

    if name in inventory:
        del inventory[name]
        print("Товар удалён")
    else:
        print("Такого товара нет")

def update_item():
    name = input("Введите название товара: ")

    if name in inventory:
        quantity = int(input("Введите новое количество: "))
        inventory[name] = quantity
        print("Количество обновлено")
    else:
        print("Такого товара нет!")

def show_inventory():
    if len(inventory) == 0:
        print("Инвентарь пуст")
    else:
        for name, quantity in inventory.items():
            print(f"{name}: {quantity}")

while True:
    print("\n1. Добавить товар")
    print("2. Удалить товар")
    print("3. Обновить количество")
    print("4. Показать инвентарь")
    print("5. Выход")
    choice = input("Выберите действие: ")
    if choice == "1":
        add_item()
    elif choice == "2":
        remove_item()
    elif choice == "3":
        update_item()
    elif choice == "4":
        show_inventory()
    elif choice == "5":
        print("Выход из программы.")
        break
    else:
        print("Неверный выбор пункта меню") """


""" text1 = input("Введите первый текст: ")
text2 = input("Введите второй текст: ")
set1 = set(text1.lower().split())
set2 = set(text2.lower().split())
words = set1 & set2
if words:
    print("Общие слова:", words)
else:
    print("Общих слов нет") """


""" def batch_generator(iterable, size):
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch
l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
size = int(input("Введите размер подсписка: "))
for batch in batch_generator(l, size):
    print(batch) """


""" def swap_dict(d):
    return {v: [k for k in d if d[k] == v] for v in d.values()}
d = {"a": 1, "b": 2, "c": 1, "d": 3}
print(swap_dict(d)) """


""" ip_set = set()
ip_count = {}
with open("logs.txt", "r") as file:
    for line in file:
        ip, status = line.split()
        ip_set.add(ip)
        if status == "200":
            if ip in ip_count:
                ip_count[ip] += 1
            else:
                ip_count[ip] = 1
print("Уникальные IP-адреса:")
print(ip_set)
print("Количество успешных запросов:")
for ip in ip_set:
    print(f"{ip}: {ip_count.get(ip, 0)}") """


def prime_generator():
    num = 2
    while True:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
        num += 1
gen = prime_generator()
for _ in range(20):
    print(next(gen))