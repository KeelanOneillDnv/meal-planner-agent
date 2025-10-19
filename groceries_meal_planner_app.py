import streamlit as st
import random

# Sample recipe database
RECIPE_DB = [
    {"name": "Spaghetti Bolognese", "ingredients": ["spaghetti", "minced beef", "tomato sauce"], "tags": ["quick"]},
    {"name": "Vegetable Stir Fry", "ingredients": ["broccoli", "carrot", "soy sauce"], "tags": ["vegetarian", "healthy"]},
    {"name": "Chicken Curry", "ingredients": ["chicken", "curry paste", "coconut milk"], "tags": ["spicy"]},
    {"name": "Grilled Cheese Sandwich", "ingredients": ["bread", "cheese", "butter"], "tags": ["quick", "vegetarian"]},
    {"name": "Salmon Salad", "ingredients": ["salmon", "lettuce", "olive oil"], "tags": ["healthy"]},
    {"name": "Beef Tacos", "ingredients": ["taco shells", "minced beef", "lettuce"], "tags": ["quick"]},
    {"name": "Pumpkin Soup", "ingredients": ["pumpkin", "onion", "cream"], "tags": ["vegetarian", "healthy"]},
    {"name": "Egg Fried Rice", "ingredients": ["rice", "egg", "peas"], "tags": ["quick"]},
    {"name": "Lentil Stew", "ingredients": ["lentils", "carrot", "celery"], "tags": ["vegetarian", "healthy"]},
    {"name": "Chicken Caesar Wrap", "ingredients": ["chicken", "wrap", "lettuce"], "tags": ["quick", "healthy"]},
]

# Streamlit UI
st.title("🥘 Groceries & Meal Planner Agent")

# Pantry input
st.header("📦 Pantry Inventory")
pantry_items = st.multiselect(
    "Select ingredients you currently have:",
    sorted({ingredient for recipe in RECIPE_DB for ingredient in recipe["ingredients"]})
)

# Meal preferences
st.header("🍽️ Meal Preferences")
selected_tags = st.multiselect(
    "Choose your meal preferences:",
    sorted({tag for recipe in RECIPE_DB for tag in recipe["tags"]})
)

# Generate weekly meal plan
st.header("📅 Weekly Meal Plan")
if st.button("Generate Meal Plan"):
    # Filter recipes based on pantry and preferences
    filtered_recipes = [
        recipe for recipe in RECIPE_DB
        if any(tag in recipe["tags"] for tag in selected_tags)
        and any(item in pantry_items for item in recipe["ingredients"])
    ]
    if not filtered_recipes:
        st.warning("No matching recipes found. Try adjusting your pantry or preferences.")
    else:
        weekly_plan = random.sample(filtered_recipes, min(7, len(filtered_recipes)))
        st.subheader("Your Weekly Meals:")
        for day, recipe in enumerate(weekly_plan, start=1):
            st.markdown(f"**Day {day}:** {recipe['name']}")

        # Generate shopping list
        st.header("🛒 Shopping List")
        all_ingredients = {ingredient for recipe in weekly_plan for ingredient in recipe["ingredients"]}
        missing_items = sorted(all_ingredients - set(pantry_items))
        if missing_items:
            st.write("You need to buy:")
            for item in missing_items:
                st.markdown(f"- {item}")
        else:
            st.success("You have all the ingredients for this week's meals!")

        # Option to download shopping list
        shopping_list_text = "\n".join(missing_items)
        st.download_button("Download Shopping List", shopping_list_text, file_name="shopping_list.txt")
