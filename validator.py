# PrepFlow Safety, Freshness & Cronometer Exporter (Step 3)

SHELLFISH_WORDS = ["shrimp", "crab", "lobster", "clam", "mussel", "oyster", "scallop"]
FINFISH_WORDS = ["cod", "salmon", "tilapia", "haddock", "halibut", "tuna", "trout"]
MAX_BUDGET = 200.00

def print_cronometer_blocks(meals):
    print("\n=== CRONOMETER-READY INGREDIENT BLOCKS ===")
    for meal in meals:
        print(f"\nRecipe Name: {meal['name']}")
        print(f"Servings: {meal['servings']}")
        print("Ingredients:")
        for item in meal["ingredients"]:
            print(f"  {item}")

def validate_meal_plan(meals, budget_cap=MAX_BUDGET):
    print("=== RUNNING PREPFLOW VALIDATOR ===\n")
    total_cost = 0.0
    all_passed = True

    for meal in meals:
        name = meal["name"]
        day = meal["day"]
        ingredients = meal["ingredients"]
        total_cost += meal["cost"]
        issues = []

        # Rule 1: Check for shellfish
        for item in ingredients:
            for bad_word in SHELLFISH_WORDS:
                if bad_word in item.lower():
                    issues.append(f"Contains shellfish ({item})")

        # Rule 2: Finfish must be on Day 1 or Day 2
        has_finfish = any(
            fish in item.lower()
            for item in ingredients
            for fish in FINFISH_WORDS
        )
        if has_finfish and day > 2:
            issues.append(f"Finfish scheduled on Day {day} (must be Day 1 or 2)")

        # Print result for this meal
        if issues:
            all_passed = False
            print(f"BLOCKED [Day {day} - {name}]: {', '.join(issues)}")
        else:
            print(f"PASSED  [Day {day} - {name}]")

    # Rule 3: Budget cap check
    print("\n--- Budget Check ---")
    if total_cost <= budget_cap:
        print(f"PASSED  [Budget]: ${total_cost:.2f} (under ${budget_cap:.2f} cap)")
    else:
        all_passed = False
        print(f"BLOCKED [Budget]: ${total_cost:.2f} (exceeds ${budget_cap:.2f} cap!)")

    print("\n=== FINAL VERDICT ===")
    if all_passed:
        print("APPROVED: Meal plan passed all safety, freshness, and budget rules.")
        print_cronometer_blocks(meals)
    else:
        print("REJECTED: Fix the blocked items above before shopping.")

# Sample Winter Meal Plan (All rules should PASS)
winter_plan = [
    {
        "day": 1,
        "name": "Sheet Pan Garlic-Herb Cod, Potatoes & Green Beans",
        "servings": 4,
        "cost": 28.00,
        "ingredients": [
            "1.5 lb raw cod fillets",
            "16 oz frozen diced potatoes",
            "12 oz frozen cut green beans",
            "2 tbsp olive oil",
            "1 tbsp fresh lemon juice",
            "1 tsp garlic powder",
            "1 tsp dried thyme",
            "0.75 tsp salt",
            "0.25 tsp black pepper",
        ],
    },
    {
        "day": 2,
        "name": "Maple-Dijon Salmon & Roasted Broccoli",
        "servings": 4,
        "cost": 32.00,
        "ingredients": [
            "1.5 lb raw salmon fillets",
            "16 oz frozen broccoli florets",
            "2 tbsp pure maple syrup",
            "1 tbsp Dijon mustard",
            "1 tbsp olive oil",
            "0.5 tsp salt",
            "0.25 tsp black pepper",
        ],
    },
    {
        "day": 3,
        "name": "Instant Pot Butternut Squash & Red Lentil Soup",
        "servings": 4,
        "cost": 18.00,
        "ingredients": [
            "12 oz frozen diced butternut squash",
            "10 oz frozen diced yellow onions",
            "1.5 cups dry red lentils",
            "13.5 oz full-fat canned coconut milk",
            "4 cups vegetable broth",
            "1 tsp garlic powder",
            "0.75 tsp salt",
        ],
    },
    {
        "day": 4,
        "name": "Instant Pot Chickpea, Kale & Potato Curry",
        "servings": 4,
        "cost": 20.00,
        "ingredients": [
            "30 oz canned chickpeas, drained and rinsed",
            "16 oz frozen diced potatoes",
            "10 oz frozen diced yellow onions",
            "14.5 oz canned diced tomatoes",
            "13.5 oz full-fat canned coconut milk",
            "2 cups vegetable broth",
            "6 oz fresh kale, chopped",
            "2 tbsp curry powder",
            "0.75 tsp salt",
        ],
    },
    {
        "day": 5,
        "name": "Baked Spinach & Sweet Potato Egg Cups",
        "servings": 6,
        "cost": 24.00,
        "ingredients": [
            "10 large eggs",
            "0.25 cup unsweetened barista oat milk",
            "12 oz frozen diced sweet potatoes",
            "3 oz fresh baby spinach",
            "1 tsp olive oil",
            "0.5 tsp salt",
            "0.25 tsp black pepper",
        ],
    },
]

validate_meal_plan(winter_plan)
