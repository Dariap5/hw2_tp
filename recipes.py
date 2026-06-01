class Ingredient:
    def __init__(self, name, quantity, unit):
        self.name = name
        self.unit = unit
        self.quantity = quantity

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, val):
        val = float(val)
        if val <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = val

    def __str__(self):
        return str(self.name) + ": " + str(self.quantity) + " " + str(self.unit)

    def __repr__(self):
        return "Ingredient('" + self.name + "', " + str(self.quantity) + ", '" + self.unit + "')"

    def __eq__(self, other):
        if type(other) != Ingredient:
            return False
        if self.name == other.name and self.unit == other.unit:
            return True
        return False


class Recipe:
    def __init__(self, title, ingredients=None):
        self.title = title
        if ingredients == None:
            self.ingredients = []
        else:
            self.ingredients = ingredients

    def add_ingredient(self, ingredient):
        for i in range(len(self.ingredients)):
            if self.ingredients[i].name == ingredient.name and self.ingredients[i].unit == ingredient.unit:
                self.ingredients[i].quantity = self.ingredients[i].quantity + ingredient.quantity
                return
        self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio):
        if type(ratio) == int or type(ratio) == float:
            if ratio > 0:
                return True
        return False

    def scale(self, ratio):
        if Recipe.is_valid_ratio(ratio) == False:
            raise ValueError()
        new_ings = []
        for ing in self.ingredients:
            new_q = ing.quantity * ratio
            new_ings.append(Ingredient(ing.name, new_q, ing.unit))
        new_recipe = Recipe(self.title, new_ings)
        return new_recipe

    def __len__(self):
        return len(self.ingredients)

    def __str__(self):
        s = self.title
        for ing in self.ingredients:
            s = s + "\n" + str(ing)
        return s


class DietaryRecipe(Recipe):
    def __init__(self, title, diet_type, ingredients=None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio):
        scaled = super().scale(ratio)
        return DietaryRecipe(scaled.title, self.diet_type, scaled.ingredients)

    def __str__(self):
        return "[" + self.diet_type + "] " + super().__str__()
