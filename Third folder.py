from smart_sorter import smart_sort

# 1. Простой список чисел или строк
numbers = [42, 10, 5, 99, 3]
sorted_numbers = smart_sort(numbers)
print("Числа:", sorted_numbers)

# 2. Список словарей (сортировка по ключу "price")
products = [
    {"title": "Ноутбук", "price": 80000},
    {"title": "Мышь", "price": 1500},
    {"title": "Клавиатура", "price": 4500}
]
cheap_first = smart_sort(products, key=lambda p: p["price"])
print("Товары:", cheap_first)

# 3. Список объектов пользовательского класса
class Player:
    def __init__(self, nickname, score):
        self.nickname = nickname
        self.score = score

players = [Player("ProGamer", 1500), Player("Novice", 200), Player("Master", 3400)]
leaderboard = smart_sort(players, key=lambda player: player.score)
print("Игроки:", [f"{p.nickname}: {p.score}" for p in leaderboard])