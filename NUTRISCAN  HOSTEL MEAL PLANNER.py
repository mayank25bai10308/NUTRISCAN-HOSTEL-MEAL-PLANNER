import datetime

# --- DATABASE: FULL WEEK SAFAL MESS MENU ---
# Extracted main items from the provided image.
# Format: "Item Name": {"cal_per_100g": kcal, "protein_per_100g": g}
weekly_menu = {
    "Monday": {
        "Breakfast": {"Idli & Sambhar": {"cal": 150, "pro": 4}, "Banana": {"cal": 89, "pro": 1}, "Bread & Butter": {"cal": 300, "pro": 8}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Lunch": {"Tawa Roti": {"cal": 290, "pro": 9}, "Aloo Mutter Rassa": {"cal": 90, "pro": 2}, "Dal Fry": {"cal": 120, "pro": 6}, "Tomato Rice": {"cal": 130, "pro": 3}},
        "Snacks": {"Bhelpuri": {"cal": 180, "pro": 3}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Dinner": {"Kadhai Mix Veg": {"cal": 100, "pro": 2}, "Egg Gravy": {"cal": 140, "pro": 10}, "Plain Rice": {"cal": 130, "pro": 3}, "Butter Roti": {"cal": 320, "pro": 9}, "Rice Kheer": {"cal": 110, "pro": 3}}
    },
    "Tuesday": {
        "Breakfast": {"Poha & Pongal": {"cal": 180, "pro": 3}, "Mix Cutfruit Salad": {"cal": 50, "pro": 1}, "Bread & Butter": {"cal": 300, "pro": 8}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Lunch": {"Plain Roti": {"cal": 290, "pro": 9}, "White Chana": {"cal": 160, "pro": 9}, "Mix Dal": {"cal": 110, "pro": 6}, "Mint/South Indian Rice": {"cal": 140, "pro": 3}},
        "Snacks": {"Dahi Vada / Fried Idli": {"cal": 200, "pro": 5}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Dinner": {"Butter Roti": {"cal": 320, "pro": 9}, "Mix Veg": {"cal": 90, "pro": 2}, "Dal Tadka": {"cal": 120, "pro": 6}, "Plain Rice": {"cal": 130, "pro": 3}, "Fruit Custard": {"cal": 100, "pro": 3}}
    },
    "Wednesday": {
        "Breakfast": {"Pav Bhaji / Upma": {"cal": 200, "pro": 4}, "Boiled Egg": {"cal": 155, "pro": 13}, "Sprouts & Banana": {"cal": 100, "pro": 5}, "Bread & Butter": {"cal": 300, "pro": 8}},
        "Lunch": {"Dal Tadka": {"cal": 120, "pro": 6}, "Mutter Pulao": {"cal": 150, "pro": 4}, "Roti": {"cal": 290, "pro": 9}, "Lobia Masala": {"cal": 130, "pro": 8}},
        "Snacks": {"Panipuri": {"cal": 150, "pro": 3}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Dinner": {"Paneer Masala": {"cal": 220, "pro": 14}, "Kadai Chicken Masala": {"cal": 180, "pro": 16}, "Plain Dal": {"cal": 110, "pro": 6}, "Roti & Rice": {"cal": 200, "pro": 6}}
    },
    "Thursday": {
        "Breakfast": {"Rawa Khichdi / Pongal": {"cal": 160, "pro": 4}, "Banana": {"cal": 89, "pro": 1}, "Bread & Butter": {"cal": 300, "pro": 8}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Lunch": {"Rajma": {"cal": 140, "pro": 8}, "Veg Sambhar": {"cal": 80, "pro": 3}, "Jeera Rice & Roti": {"cal": 200, "pro": 5}, "Seasonal Veg": {"cal": 80, "pro": 2}},
        "Snacks": {"Noodles / Fried Idli": {"cal": 180, "pro": 4}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Dinner": {"Egg Gravy": {"cal": 140, "pro": 10}, "Green Peas Masala": {"cal": 110, "pro": 4}, "Dal Fry": {"cal": 120, "pro": 6}, "Butter Roti & Rice": {"cal": 200, "pro": 6}, "Suji Halwa": {"cal": 250, "pro": 3}}
    },
    "Friday": {
        "Breakfast": {"Daliya / Poha": {"cal": 150, "pro": 4}, "Boiled Egg": {"cal": 155, "pro": 13}, "Sprouts & Fruit": {"cal": 90, "pro": 4}, "Bread & Butter": {"cal": 300, "pro": 8}},
        "Lunch": {"Lauki Chana": {"cal": 100, "pro": 5}, "Dal Fry": {"cal": 120, "pro": 6}, "Plain Rice & Roti": {"cal": 200, "pro": 6}, "Veg Aviyal": {"cal": 110, "pro": 2}},
        "Snacks": {"Black Channa Sundal": {"cal": 160, "pro": 8}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Dinner": {"Chicken Masala": {"cal": 190, "pro": 18}, "Kadai Paneer": {"cal": 230, "pro": 14}, "Dal Tadaka": {"cal": 120, "pro": 6}, "Roti & Rice": {"cal": 200, "pro": 6}}
    },
    "Saturday": {
        "Breakfast": {"Vermicelli Upma": {"cal": 170, "pro": 3}, "Mix Cutfruit Salad": {"cal": 50, "pro": 1}, "Bread & Butter": {"cal": 300, "pro": 8}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Lunch": {"Aloo Palak": {"cal": 90, "pro": 3}, "Garlic Dal": {"cal": 120, "pro": 6}, "Ghee Rice & Roti": {"cal": 220, "pro": 5}, "Curd": {"cal": 60, "pro": 3}},
        "Snacks": {"Sweet Corn Salad": {"cal": 100, "pro": 3}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Dinner": {"Veg Pulao": {"cal": 150, "pro": 3}, "Lobia Gravy": {"cal": 130, "pro": 8}, "Toor Dal Fry": {"cal": 120, "pro": 6}, "Roti & Rice": {"cal": 200, "pro": 6}}
    },
    "Sunday": {
        "Breakfast": {"Uthappam & Sambhar": {"cal": 160, "pro": 4}, "Boiled Egg": {"cal": 155, "pro": 13}, "Sprouts & Banana": {"cal": 100, "pro": 5}, "Bread & Butter": {"cal": 300, "pro": 8}},
        "Lunch": {"Veg / Chicken Biryani": {"cal": 200, "pro": 10}, "Dal Kolhapuri": {"cal": 130, "pro": 6}, "Butter Paneer Masala": {"cal": 240, "pro": 12}, "Roti": {"cal": 290, "pro": 9}},
        "Snacks": {"White Sauce Pasta": {"cal": 250, "pro": 6}, "Milk/Tea": {"cal": 60, "pro": 3}},
        "Dinner": {"Aloo White Peas Masal": {"cal": 140, "pro": 6}, "Dal Tadka": {"cal": 120, "pro": 6}, "Plain Rice & Roti": {"cal": 200, "pro": 6}, "Halwa": {"cal": 250, "pro": 2}}
    }
}

def get_current_datetime_info():
    """Fetches real-time date and day of the week."""
    now = datetime.datetime.now()
    current_date_time = now.strftime("%A, %B %d, %Y at %I:%M:%S %p")
    current_day = now.strftime("%A")
    return current_date_time, current_day

def calculate_tdee(weight, height, age, gender, activity_level):
    """Calculates Maintenance Calories (TDEE)."""
    if gender.lower() == 'm':
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
        
    multipliers = {'1': 1.2, '2': 1.375, '3': 1.55, '4': 1.725}
    return bmr * multipliers.get(activity_level, 1.2)

def generate_daily_plan(tdee, current_day):
    """Generates the full day's meal plan based on the current day."""
    meal_splits = {"Breakfast": 0.25, "Lunch": 0.35, "Snacks": 0.10, "Dinner": 0.30}
    
    # Check if the day exists in our database (failsafe)
    if current_day not in weekly_menu:
        print(f"\nError: Could not find menu data for {current_day}.")
        return

    todays_menu = weekly_menu[current_day]
    total_daily_protein = 0

    print("\n" + "="*60)
    print(f"🎯 TARGET MAINTENANCE CALORIES: {tdee:.0f} kcal")
    print("="*60)

    for meal_name, items in todays_menu.items():
        target_cals = tdee * meal_splits[meal_name]
        print(f"\n🍽️ {meal_name.upper()} (Calorie Allowance: {target_cals:.0f} kcal)")
        print("-" * 60)
        
        cals_per_item = target_cals / len(items)
        meal_protein = 0
        
        for item, macros in items.items():
            grams_needed = (cals_per_item / macros['cal']) * 100
            protein_yield = (grams_needed / 100) * macros['pro']
            
            meal_protein += protein_yield
            total_daily_protein += protein_yield
            
            print(f"  • {item:<25} -> Eat approx: {grams_needed:>4.0f}g")
            
        print("-" * 60)
        print(f"    Total Protein for {meal_name}: {meal_protein:.1f}g")

    print("\n" + "="*60)
    print(f"📊 END OF DAY SUMMARY")
    print("="*60)
    print(f"Total Expected Protein Intake Today: {total_daily_protein:.1f}g")
    print("="*60)

def main():
    print("🍱 Welcome to NutriScan: Safal Mess 7-Day Planner 🍱\n")
    
    # 1. Fetch and Display Exact Date and Time
    current_date_time, current_day = get_current_datetime_info()
    print(f"🕒 Current Date & Time: {current_date_time}")
    print(f"📅 Active Menu Loaded: {current_day.upper()}\n")
    
    # 2. Get User Metrics
    try:
        age = int(input("Enter your age: "))
        gender = input("Enter your gender (M/F): ")
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in cm: "))
        
        print("\nActivity Levels: \n1: Sedentary \n2: Lightly Active \n3: Moderately Active \n4: Very Active")
        activity = input("Choose activity level (1-4): ")
        
        # 3. Calculate and Display
        tdee = calculate_tdee(weight, height, age, gender, activity)
        generate_daily_plan(tdee, current_day)
        
    except ValueError:
        print("Invalid input. Please use numerical values for age, height, and weight.")

if __name__ == "__main__":
    main()