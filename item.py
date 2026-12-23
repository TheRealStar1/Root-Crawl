class Item:
    def __init__(self, name):
        self.name = name
        self.typ = None

    def use(self, player):
        if self.typ == "potion":
            player.health += self.healing_amount
            print(f"You used {self.name} and healed for {self.healing_amount} health.")

    def equip(self, player):
        if self.typ == "weapon":
            player.damage += self.damage
            print(f"You equipped {self.name} and increased your damage by {self.damage}.")
        elif self.typ == "armor":
            player.defense += self.defense
            print(f"You equipped {self.name} and increased your defense by {self.defense}.")

class Weapon(Item):
    def __init__(self, name, damage):
        super().__init__(name)
        self.damage = damage
        self.typ = "weapon"

class Armor(Item):
    def __init__(self, name, defense):
        super().__init__(name)
        self.defense = defense
        self.typ = "armor"

class Potion(Item):
    def __init__(self, name, healing_amount):
        super().__init__(name)
        self.healing_amount = healing_amount
        self.typ = "potion"
