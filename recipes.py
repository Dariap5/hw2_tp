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


class ShoppingList:
    def __init__(self):
        self._items = []

    def add_recipe(self, recipe, portions):
        if portions <= 0:
            raise ValueError("Количество порций должно быть положительным")
        scaled = recipe.scale(portions)
        for ing in scaled.ingredients:
            self._items.append((ing, recipe.title))

    def remove_recipe(self, title):
        temp = []
        for tup in self._items:
            if tup[1] != title:
                temp.append(tup)
        self._items = temp

    def get_list(self):
        d = {}
        for tup in self._items:
            ing = tup[0]
            key = (ing.name, ing.unit)
            if key in d:
                d[key] = d[key] + ing.quantity
            else:
                d[key] = ing.quantity

        res = []
        for key in d:
            name = key[0]
            unit = key[1]
            q = d[key]
            res.append(Ingredient(name, q, unit))

        res.sort(key=lambda x: x.name)
        return res

    def __add__(self, other):
        result = ShoppingList()
        result._items = list(self._items) + list(other._items)
        return result
