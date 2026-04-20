import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from PIL import Image as PILImage
import webbrowser
import pickle
import os

# ----------------- Load trained TF-IDF and DataFrame -----------------
with open("recipe_search_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

df = pd.read_csv("recipe_data_with_images.csv")

# Fill NaN values to avoid errors
df['ingredients_text'] = df['ingredients_text'].fillna("")
df['Instructions'] = df['Instructions'].fillna("")
df['Title'] = df['Title'].fillna("")
df['Image_Path'] = df['Image_Path'].fillna("")

# ----------------- YouTube search link generator -----------------
def get_youtube_search_link(recipe_name):
    query = recipe_name.replace(" ", "+") + "+recipe"
    url = f"https://www.youtube.com/results?search_query={query}"
    return url

# ----------------- Recipe search function -----------------
def search_recipe(user_input, top_n=3):
    user_vec = vectorizer.transform([user_input])
    X = vectorizer.transform(df['ingredients_text'])
    sim_scores = cosine_similarity(user_vec, X)[0]
    top_indices = sim_scores.argsort()[-top_n:][::-1]
    
    results = []
    for idx in top_indices:
        r = {
            "Title": df.iloc[idx]['Title'],
            "Ingredients": df.iloc[idx]['Ingredients'],
            "Instructions": df.iloc[idx]['Instructions'],
            "Image_Path": df.iloc[idx]['Image_Path'],
            "Score": sim_scores[idx],
            "YouTube": get_youtube_search_link(df.iloc[idx]['Title'])
        }
        results.append(r)
    return results

# ----------------- Display results locally -----------------
def display_recipe_results(results):
    for r in results:
        print("\nRecipe:", r['Title'], "Score:", round(r['Score'], 3))
        print("Ingredients:", r['Ingredients'])
        print("Instructions:", r['Instructions'][:200], "...\n")
        
        # Show image if path exists
        if os.path.exists(r['Image_Path']):
            img = PILImage.open(r['Image_Path'])
            img.show()
        else:
            print("[Image not found]")

        # Open YouTube link in default browser
        print("YouTube link:", r['YouTube'])
        open_link = input("Open YouTube link in browser? (y/n): ")
        if open_link.lower() == 'y':
            webbrowser.open(r['YouTube'])
