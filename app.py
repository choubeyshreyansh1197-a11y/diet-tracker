from flask import Flask, render_template, request

app = Flask(__name__)

# Nutritional values per 100g (approximate)
FOOD_DB = {
    "boiled_rice": {
        "name": "Boiled Rice",
        "protein": 2.5,
        "carbs": 28.0,
        "fat": 0.3,
        "calories": 130
    },
    "roti": {
        "name": "Roti (Wheat Chapati)",
        "protein": 3.1,
        "carbs": 18.0,
        "fat": 1.0,
        "calories": 100
    },
    "dal": {
        "name": "Dal (Cooked Lentils)",
        "protein": 9.0,
        "carbs": 20.0,
        "fat": 1.0,
        "calories": 116
    },
    "milk": {
        "name": "Milk (Toned)",
        "protein": 3.4,
        "carbs": 5.0,
        "fat": 1.5,
        "calories": 60
    },
    "egg_boiled": {
        "name": "Boiled Egg",
        "protein": 13.0,
        "carbs": 1.1,
        "fat": 11.0,
        "calories": 155
    },
    "paneer": {
        "name": "Paneer",
        "protein": 18.0,
        "carbs": 2.0,
        "fat": 20.0,
        "calories": 265
    },
    "chicken_breast": {
        "name": "Chicken Breast (Cooked)",
        "protein": 31.0,
        "carbs": 0.0,
        "fat": 3.6,
        "calories": 165
    },
    "banana": {
        "name": "Banana",
        "protein": 1.1,
        "carbs": 23.0,
        "fat": 0.3,
        "calories": 96
    },
    "apple": {
        "name": "Apple",
        "protein": 0.3,
        "carbs": 14.0,
        "fat": 0.2,
        "calories": 52
    },
    "almonds": {
        "name": "Almonds",
        "protein": 21.0,
        "carbs": 22.0,
        "fat": 49.0,
        "calories": 579
    }
}


@app.route("/", methods=["GET", "POST"])
def index():
    total = None
    items = []

    if request.method == "POST":
        total = {
            "protein": 0.0,
            "carbs": 0.0,
            "fat": 0.0,
            "calories": 0.0
        }

        # We allow up to 5 items in the form
        for i in range(1, 6):
            food_key = request.form.get(f"food_{i}")
            grams_str = request.form.get(f"grams_{i}")

            if not food_key or not grams_str:
                continue

            try:
                grams = float(grams_str)
            except ValueError:
                continue

            food_data = FOOD_DB.get(food_key)
            if not food_data:
                continue

            factor = grams / 100.0

            protein = food_data["protein"] * factor
            carbs = food_data["carbs"] * factor
            fat = food_data["fat"] * factor
            calories = food_data["calories"] * factor

            item_summary = {
                "name": food_data["name"],
                "grams": grams,
                "protein": round(protein, 2),
                "carbs": round(carbs, 2),
                "fat": round(fat, 2),
                "calories": round(calories, 2)
            }

            items.append(item_summary)

            total["protein"] += protein
            total["carbs"] += carbs
            total["fat"] += fat
            total["calories"] += calories

        # Round totals
        if items:
            total["protein"] = round(total["protein"], 2)
            total["carbs"] = round(total["carbs"], 2)
            total["fat"] = round(total["fat"], 2)
            total["calories"] = round(total["calories"], 2)

            # Macro calories
            protein_cal = total["protein"] * 4
            carbs_cal = total["carbs"] * 4
            fat_cal = total["fat"] * 9

            if total["calories"] > 0:
                total["protein_pct"] = round(protein_cal / total["calories"] * 100, 1)
                total["carbs_pct"] = round(carbs_cal / total["calories"] * 100, 1)
                total["fat_pct"] = round(fat_cal / total["calories"] * 100, 1)
            else:
                total["protein_pct"] = total["carbs_pct"] = total["fat_pct"] = 0.0

    return render_template("index.html", foods=FOOD_DB, total=total, items=items)


if __name__ == "__main__":
    app.run(debug=True)
