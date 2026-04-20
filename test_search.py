from recipe_search_system import search_recipe, display_recipe_results

user_ingredients = input("Enter ingredients: ")
results = search_recipe(user_ingredients, top_n=3)
display_recipe_results(results)
