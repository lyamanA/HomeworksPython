# 1. Базовый класс
#
# Создайте базовый класс Character.
#
# У каждого персонажа должны быть:
#
# имя
# здоровье
# сила атаки
#
# Персонаж должен уметь:
#
# атаковать другого персонажа
# получать урон
# выводить информацию о себе
# 2. Наследование
#
# Создайте несколько классов-наследников от класса Character:
#
# Warrior (воин)
# Mage (маг)
# Archer (лучник)
#
# Каждый класс должен иметь:
#
# свои особенности
# свою реализацию атаки
# 3. Полиморфизм
#
# Реализуйте полиморфизм для метода атаки.
#
# Программа должна позволять хранить всех персонажей в одном списке и
# вызывать метод атаки одинаково для всех, но работать он должен по-разному
# в зависимости от типа персонажа.
#
# 4. Магические методы
#
# В программе необходимо реализовать следующие магические методы:
#
# __str__ — вывод информации о персонаже
# __add__ — объединение двух персонажей (например, создание команды)
# __lt__ — сравнение персонажей
# __eq__ — проверка персонажей на равенство
# __len__ — возвращает некоторую числовую характеристику персонажа
# __bool__ — возвращает True, если персонаж жив, иначе False
#
#
# Программа должна позволять:
#
# создавать персонажей разных типов
# выводить информацию о персонаже
# сравнивать персонажей
# проверять, жив персонаж или нет
# объединять персонажей
# атаковать друг друга

class Character:
    def __init__(self, name ,health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self, other):
        print(f"{self.name} is attacking {other.name} with {self.attack_power}")
        other.take_damage(self.attack_power)

    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0
        print(f"{self.name} takes {damage} damage. Health remaining: {self.health}")

    def __str__(self):
        return f"Character: {self.name} ,Health: {self.health}, Attack Power:{self.attack_power}"

    def __add__(self, other):
        # return f"Team: {self.name} and {other.name}"
        return [self, other]

    def __lt__(self, other):
        return self.health < other.health

    def __eq__(self, other):
        return self.name == other.name

    def __len__(self):
        return self.health + self.attack_power

    def __bool__(self):
        return self.health > 0

class Warrior(Character):
    def __init__(self,name, health, attack_power, armor):
        super().__init__(name,health,attack_power)
        self.armor = armor

    def take_damage(self, damage):
        actual_damage = max(0, damage - self.armor)
        super().take_damage(actual_damage)
        print(f"Armor absorbed {damage - actual_damage} damage")

class Mage(Character):
    def __init__(self,name,health,attack_power,mana):
        super().__init__(name,health,attack_power)
        self.mana = mana

    def attack(self, other):
        magic_bonus = self.mana//2
        total_damage = self.attack_power + magic_bonus
        print(f"{self.name} casts a spell on {other.name} Damage: {total_damage}")
        other.take_damage(total_damage)

class Archer(Character):
    def __init__(self,name,health,attack_power,arrows_count):
        super().__init__(name,health,attack_power)
        self.arrows = arrows_count

    def attack(self, other):
        if self.arrows > 0:
            self.arrows -= 1
            print(f"{self.name} attacks {other.name} with {self.arrows} arrows")
            other.take_damage(self.attack_power)
        else:
            print(f"{self.name} is out of arrows! He can't attack.")

    def __str__(self):
        # количество стрел в общую информацию
        base_info = super().__str__()
        return f"{base_info}, Стрел: {self.arrows}"


heroes = [
    Warrior("Arthur", 100, 15, 5),
    Mage("Gandalf", 70, 10, 40),
    Archer("Legolas", 80, 12, 2)
]

boss = Character("Dragon", 200, 20)
print("--- Battle Starts! ---")
for hero in heroes:
    hero.attack(boss)
    print("-" * 20)

hero1 = Warrior("Arthur", 100, 15, 5)
hero2 = Mage("Gandalf", 70, 10, 40)

# print(hero1)
# print(hero2)

team = hero1 + hero2
# print(team)
print("TEAM:")
for member in team:
    print(member)
# print(hero2 < hero1)
# print(len(hero1))
#
# if hero1:
#     print(f"{hero1.name} still fighting")
# else:
#     print(f"{hero1.name} fell in battle")