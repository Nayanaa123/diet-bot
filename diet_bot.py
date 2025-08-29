
diet_tips = {
    "breakfast": "Breakfast is the most important meal! Try a balance of protein, complex carbs, and healthy fats. Examples: oats with nuts and fruits, eggs with vegetables, smoothies with spinach and banana.",
    "lunch": "For lunch, include lean protein, whole grains, and plenty of vegetables. Examples: grilled chicken with quinoa and salad, tofu stir-fry with brown rice.",
    "dinner": "Keep dinner light and protein-rich. Avoid heavy carbs late at night. Examples: baked fish with steamed veggies, lentil soup with a small portion of rice.",
    "snack": "Healthy snacks help maintain energy. Options: nuts, fruits, yogurt, roasted chickpeas, vegetable sticks with hummus.",
    "weight loss": "Focus on a calorie deficit. Eat high-fiber foods, lean protein, and vegetables. Avoid sugary drinks, fried foods, and processed snacks. Drink plenty of water.",
    "weight gain": "Eat nutrient-rich, high-calorie foods. Include protein, healthy fats, and complex carbs. Examples: peanut butter, eggs, oats, nuts, smoothies, and strength training to build muscle.",
    "hydration": "Drink at least 2-3 liters of water daily. Herbal teas and infused water are good too. Limit sugary drinks and excessive caffeine.",
    "healthy habits": "Sleep 7-8 hours per night, exercise regularly, manage stress, avoid smoking and excessive alcohol, and practice mindful eating.",
    "cheat day": "Having a small cheat meal once a week is okay! Don’t overeat or skip meals to compensate. Enjoy in moderation.",
    "pre workout": "Eat a light snack 30-60 mins before exercise for energy. Examples: banana, oats, peanut butter toast, yogurt with fruits.",
    "post workout": "Refuel after exercise with protein and carbs. Examples: protein shake, eggs with toast, chicken with rice and veggies.",
    "vitamins": "Eat a variety of colorful fruits and vegetables for vitamins and minerals. Consider supplementation only if recommended by a doctor.",
    "fiber": "Include whole grains, beans, fruits, and vegetables to improve digestion and keep you full longer.",
    "protein": "Protein helps build muscles and repair tissue. Include eggs, chicken, fish, tofu, lentils, nuts, and dairy.",
    "carbs": "Choose complex carbs like oats, brown rice, quinoa, and whole wheat bread over refined carbs.",
    "fats": "Healthy fats are essential. Include avocados, olive oil, nuts, seeds, and fatty fish.",
    "immune boost": "Eat foods rich in vitamin C (citrus fruits), vitamin D (eggs, sunlight), and antioxidants (berries, green tea) to strengthen immunity."
};


print("👋 Hello! I am DietBot. Ask me about meals, weight, hydration, and healthy habits.")
print("Type 'bye' anytime to exit.\n")


while True:
    user_input = input("You: ").lower()
    
    if user_input == "bye":
        print("DietBot: Bye! Stay healthy and happy! 🥗")
        break
    
    elif user_input in diet_tips:
        print("DietBot:", diet_tips[user_input])
    
    else:
        print("DietBot: Sorry, I can give advice only about meals, snacks, hydration, and diet tips.")