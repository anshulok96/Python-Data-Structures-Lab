# Python Data Structures Lab - Complete Solution

# ---------------- Exercise 0 ----------------
def example_list_function():
    example_list = ['Apple', 'Banana', 'Mango']
    for element in example_list:
        print(element)

print("\n--- Exercise 0 ---")
example_list_function()


# ---------------- Exercise 1 ----------------
def manage_students():
    students = ["Rishabh", "Aman", "Priya"]

    first_student = students[1]      # second student
    last_student = students[-1]      # last student

    return first_student, last_student

print("\n--- Exercise 1 ---")
print('Exercise 1:', manage_students())


# ---------------- Exercise 2 ----------------
def combine_foods():
    foods = ("Pizza", "Burger", "Pasta")
    meal = ""

    for food in foods:
        meal += food + " "

    return meal.strip()

print("\n--- Exercise 2 ---")
print('Exercise 2:', combine_foods())


# ---------------- Exercise 3 ----------------
def slice_foods():
    foods = ("Pizza", "Burger", "Pasta")
    last_two_foods = foods[-2:]   # slicing

    return last_two_foods

print("\n--- Exercise 3 ---")
print('Exercise 3:', slice_foods())


# ---------------- Exercise 4 ----------------
def hometown_info():
    home_town = {
        "city": "Kota",
        "state": "Rajasthan",
        "population": 1000000
    }

    home_town_message = f"I was born in {home_town['city']}, {home_town['state']} - population of {home_town['population']}"

    return home_town_message

print("\n--- Exercise 4 ---")
print('Exercise 4:', hometown_info())


# ---------------- Exercise 5 ----------------
def list_home_town_items():
    home_town = {
        "city": "Kota",
        "state": "Rajasthan",
        "population": 1000000
    }

    home_town_items = []

    for key, value in home_town.items():
        home_town_items.append(f"{key} = {value}")

    return home_town_items

print("\n--- Exercise 5 ---")
print('Exercise 5:', list_home_town_items())