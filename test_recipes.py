from recipes import Ingredient, Recipe, ShoppingList


def test_ingredient_create():
    ing = Ingredient("Мука", 500, "г")
    assert ing.name == "Мука"
    assert ing.quantity == 500.0
    assert ing.unit == "г"


def test_ingredient_str():
    ing = Ingredient("Мука", 500, "г")
    assert str(ing) == "Мука: 500.0 г"


def test_ingredient_eq_same():
    a = Ingredient("Мука", 500, "г")
    b = Ingredient("Мука", 100, "г")
    assert a == b


def test_ingredient_eq_diff_name():
    a = Ingredient("Мука", 500, "г")
    b = Ingredient("Сахар", 500, "г")
    assert a != b


def test_ingredient_eq_diff_unit():
    a = Ingredient("Молоко", 500, "мл")
    b = Ingredient("Молоко", 500, "л")
    assert a != b


def test_recipe_create():
    r = Recipe("Борщ", [])
    assert r.title == "Борщ"
    assert r.ingredients == []


def test_add_ingredient_new():
    r = Recipe("Салат")
    ing = Ingredient("Огурец", 2, "шт")
    r.add_ingredient(ing)
    assert len(r) == 1


def test_add_ingredient_merge():
    r = Recipe("Тест")
    r.add_ingredient(Ingredient("Мука", 200, "г"))
    r.add_ingredient(Ingredient("Мука", 300, "г"))
    assert len(r) == 1
    assert r.ingredients[0].quantity == 500.0


def test_scale():
    r = Recipe("Пицца")
    r.add_ingredient(Ingredient("Мука", 100, "г"))
    r2 = r.scale(2)
    assert r2 is not r
    assert r2.ingredients[0].quantity == 200.0


def test_scale_bad_ratio():
    r = Recipe("Суп")
    try:
        r.scale(0)
        assert False
    except ValueError:
        pass


def test_recipe_len():
    r = Recipe("Обед")
    r.add_ingredient(Ingredient("Рис", 100, "г"))
    r.add_ingredient(Ingredient("Мясо", 200, "г"))
    r.add_ingredient(Ingredient("Рис", 50, "г"))
    assert len(r) == 2


def test_add_recipe():
    sl = ShoppingList()
    r = Recipe("Омлет")
    r.add_ingredient(Ingredient("Яйца", 2, "шт"))
    sl.add_recipe(r, 2)
    assert sl._items[0][0].quantity == 4.0


def test_add_recipe_bad_portions():
    sl = ShoppingList()
    r = Recipe("Суп")
    try:
        sl.add_recipe(r, 0)
        assert False
    except ValueError:
        pass


def test_remove_recipe():
    sl = ShoppingList()
    r1 = Recipe("Салат")
    r1.add_ingredient(Ingredient("Помидор", 1, "шт"))
    r2 = Recipe("Суп")
    r2.add_ingredient(Ingredient("Картофель", 3, "шт"))
    sl.add_recipe(r1, 1)
    sl.add_recipe(r2, 1)
    sl.remove_recipe("Салат")
    assert len(sl._items) == 1


def test_get_list():
    sl = ShoppingList()
    r1 = Recipe("Торт")
    r1.add_ingredient(Ingredient("Мука", 200, "г"))
    r2 = Recipe("Печенье")
    r2.add_ingredient(Ingredient("Мука", 100, "г"))
    sl.add_recipe(r1, 1)
    sl.add_recipe(r2, 1)
    lst = sl.get_list()
    assert lst[0].quantity == 300.0


def test_shopping_list_add():
    sl1 = ShoppingList()
    sl2 = ShoppingList()
    r = Recipe("Блинчики")
    r.add_ingredient(Ingredient("Молоко", 500, "мл"))
    sl1.add_recipe(r, 1)
    sl2.add_recipe(r, 1)
    sl3 = sl1 + sl2
    assert len(sl3._items) == 2
    assert len(sl1._items) == 1
