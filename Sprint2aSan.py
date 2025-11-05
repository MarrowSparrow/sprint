"""My Sprint 1 project — Power Optimizer Game"""
__author__ = "Adan Sanchez-Garcia"

import random

print("Welcome to", end=" ")
print("The Power Optimizer!")
print("-" * 50)

# def
def get_int(prompt, min_value=0):
    while True:
        try:
            n = int(input(prompt))
            if n < min_value:
                print(f"Please enter a number ≥ {min_value}.")
                continue
            return n
        except ValueError:
            print("Please enter a whole number.")

def compute_avgs(items):
    total = sum(items.values())
    count = len(items)
    power_level = total / count
    visual_level = total // count
    return power_level, visual_level

def classify(items, visual_level):
    low, on_level, high = [], [], []
    for name, val in items.items():
        if val < visual_level:
            low.append(f"{name}: {val}")
        elif val > visual_level:
            high.append(f"{name}: {val}")
        else:
            on_level.append(f"{name}: {val}")
    return low, on_level, high

def show_state(items):
    power_level, visual_level = compute_avgs(items)
    low, on_level, high = classify(items, visual_level)

    print("\n" + "=" * 50)
    print(f"Your average power (exact) = {power_level:.2f}")
    print(f"Your average power (displayed) = {visual_level}")
    print("-" * 50)
    for k in ["Kinetic","Energy","Heavy","Helmet","Arms","Chest","Legs","Class Item"]:
        print(f"{k:10s}: {items[k]}")
    print("-" * 50)
    print("Low  :", ", ".join(low) if low else "none")
    print("Even :", ", ".join(on_level) if on_level else "none")
    print("High :", ", ".join(high) if high else "none")
    print("=" * 50 + "\n")

def apply_drop(items, activity_kind):
    _, visual = compute_avgs(items)
    target_names = list(items.keys())
    chosen = random.choice(target_names)
    before = items[chosen]

    if activity_kind == "powerful":
        new_val = max(before, visual + 1)
        label = "Powerful"
    elif activity_kind == "pinnacle":
        new_val = max(before, visual + 2)
        label = "Pinnacle"
    else:
        print("Unknown activity.")
        return

    items[chosen] = new_val
    print(f"{label} drop! {chosen} {before} → {new_val}")

def sprint2_demo(items):
    print("demo for other stuff")

    avg_exact, avg_display = compute_avgs(items)
    print(f"Displayed avg = {avg_display}, Exact avg = {avg_exact:.2f}")

    if avg_display > 150 and avg_display <= 200:
        print("mid power")
    elif avg_display > 200:
        print("high power")
    else:
        print("low power")

    # membership (in) ; shortcut operator (+=) ; for/range
    total = 0
    for i in range(len(items)):
        slot_name = list(items.keys())[i]
        total += items[slot_name]
    print(f"Rechecked total = {total}")

    #while loop
    count = 0
    value = min(items.values())
    while value < avg_display:
        value += 1
        count += 1
    print(f"It took {count} steps for the lowest slot to catch up to the average.")

    # not or
    if not ("Helmet" in items) or avg_display < 100:
        print("no helmet or low power")
    else:
        print("")

#

slots = [
    ("Kinetic",    "highest Kinetic weapons"),
    ("Energy",     "highest Energy weapon"),
    ("Heavy",      "highest Heavy weapons"),
    ("Helmet",     "highest Helmet"),
    ("Arms",       "highest Arms"),
    ("Chest",      "highest Chest"),
    ("Legs",       "highest Legs"),
    ("Class Item", "highest Class Item"),
]

account = {}
for name, phrase in slots:
    account[name] = get_int(f"Please give your {phrase} power: ")

show_state(account)

# main visuals

menu = (
    "\nChoose an activity (type the letter):\n"
    "  [P] Powerful drop\n"
    "  [N] Pinnacle drop\n"
    "  [S] Show gear\n"
    "  [D] Sprint 2 demo\n"
    "  [Q] Quit\n"
)

while True:
    choice = input(menu).strip().lower()

    if choice == "p":
        apply_drop(account, "powerful")
        show_state(account)
    elif choice == "n":
        apply_drop(account, "pinnacle")
        show_state(account)
    elif choice == "s":
        show_state(account)
    elif choice == "d":
        sprint2_demo(account)
    elif choice == "q":
        print("Thanks for playing The Power Optimizer!")
        break
    else:
        print("Please choose P, N, S, or Q.")