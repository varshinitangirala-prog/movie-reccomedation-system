import tkinter as tk
from tkinter import messagebox
import random

# =====================================
# FUNCTION TO PREDICT MOVIE RATING
# =====================================

def predict_movie():

    # GET VALUES FROM INPUT BOXES
    budget_text = entry_budget.get()
    popularity_text = entry_popularity.get()
    runtime_text = entry_runtime.get()

    # CHECK EMPTY VALUES
    if budget_text == "" or popularity_text == "" or runtime_text == "":

        messagebox.showerror(
            "Input Error",
            "Please fill all fields"
        )

        return

    try:

        # CONVERT VALUES
        budget = float(budget_text)
        popularity = float(popularity_text)
        runtime = float(runtime_text)

        # SIMPLE RATING FORMULA
        rating = (
            (budget / 100000000) * 2 +
            (popularity / 50) * 3 +
            (runtime / 180) * 2 +
            random.uniform(1, 2)
        )

        # LIMIT TO 10
        if rating > 10:
            rating = 10

        # CATEGORY
        if rating >= 8:
            category = "🔥 BLOCKBUSTER MOVIE"
            color = "#ff1493"

        elif rating >= 6:
            category = "🎬 HIT MOVIE"
            color = "#00bfff"

        elif rating >= 4:
            category = "🙂 AVERAGE MOVIE"
            color = "#ff69b4"

        else:
            category = "❌ FLOP MOVIE"
            color = "#1e90ff"

        # RANDOM REVIEW
        reviews = [
            "Audience may enjoy this movie 🎉",
            "Strong entertainment value 🍿",
            "Can become a trending movie 🌟",
            "High success possibilities 🎬",
            "Interesting concept and visuals ✨"
        ]

        # SHOW OUTPUT
        result_label.config(
            text="⭐ Predicted Rating : " + str(round(rating, 2)) + " / 10",
            fg=color
        )

        category_label.config(
            text=category,
            fg=color
        )

        review_label.config(
            text=random.choice(reviews)
        )

    except:

        messagebox.showerror(
            "Input Error",
            "Enter only numbers"
        )

# =====================================
# CLEAR FUNCTION
# =====================================

def clear_fields():

    entry_budget.delete(0, tk.END)
    entry_popularity.delete(0, tk.END)
    entry_runtime.delete(0, tk.END)

    result_label.config(text="")
    category_label.config(text="")
    review_label.config(text="")

# =====================================
# MAIN WINDOW
# =====================================

root = tk.Tk()

root.title("Movie Rating Predictor")

root.geometry("900x720")

root.configure(bg="#eef4ff")

# =====================================
# HEADER
# =====================================

header = tk.Frame(
    root,
    bg="#ff4da6",
    height=120
)

header.pack(fill="x")

title = tk.Label(
    header,
    text="🎬 MOVIE RATING PREDICTOR",
    font=("Arial", 28, "bold"),
    bg="#ff4da6",
    fg="white"
)

title.pack(pady=(20, 5))

subtitle = tk.Label(
    header,
    text="Movie Analysis System",
    font=("Arial", 13),
    bg="#ff4da6",
    fg="white"
)

subtitle.pack()

# =====================================
# MAIN CARD
# =====================================

card = tk.Frame(
    root,
    bg="#b8dcff",
    padx=60,
    pady=40
)

card.pack(pady=35)

# =====================================
# TITLE
# =====================================

form_title = tk.Label(
    card,
    text="Enter Movie Details",
    font=("Arial", 22, "bold"),
    bg="#b8dcff",
    fg="#003366"
)

form_title.grid(row=0, column=0, pady=(0, 30))

# =====================================
# BUDGET
# =====================================

budget_label = tk.Label(
    card,
    text="💰 Movie Budget",
    font=("Arial", 14, "bold"),
    bg="#b8dcff",
    fg="#003366"
)

budget_label.grid(row=1, column=0, sticky="w")

entry_budget = tk.Entry(
    card,
    font=("Arial", 14),
    width=35,
    bd=2
)

entry_budget.grid(row=2, column=0, pady=10, ipady=8)

# =====================================
# POPULARITY
# =====================================

popularity_label = tk.Label(
    card,
    text="🔥 Popularity Score",
    font=("Arial", 14, "bold"),
    bg="#b8dcff",
    fg="#003366"
)

popularity_label.grid(row=3, column=0, sticky="w")

entry_popularity = tk.Entry(
    card,
    font=("Arial", 14),
    width=35,
    bd=2
)

entry_popularity.grid(row=4, column=0, pady=10, ipady=8)

# =====================================
# RUNTIME
# =====================================

runtime_label = tk.Label(
    card,
    text="⏱ Runtime (Minutes)",
    font=("Arial", 14, "bold"),
    bg="#b8dcff",
    fg="#003366"
)

runtime_label.grid(row=5, column=0, sticky="w")

entry_runtime = tk.Entry(
    card,
    font=("Arial", 14),
    width=35,
    bd=2
)

entry_runtime.grid(row=6, column=0, pady=10, ipady=8)

# =====================================
# BUTTON FRAME
# =====================================

button_frame = tk.Frame(
    root,
    bg="#eef4ff"
)

button_frame.pack(pady=20)

# =====================================
# PREDICT BUTTON
# =====================================

predict_button = tk.Button(
    button_frame,
    text="🎯 Predict Rating",
    font=("Arial", 14, "bold"),
    bg="#ff1493",
    fg="white",
    padx=30,
    pady=12,
    bd=0,
    command=predict_movie
)

predict_button.grid(row=0, column=0, padx=20)

# =====================================
# CLEAR BUTTON
# =====================================

clear_button = tk.Button(
    button_frame,
    text="🗑 Clear",
    font=("Arial", 14, "bold"),
    bg="#00bfff",
    fg="white",
    padx=30,
    pady=12,
    bd=0,
    command=clear_fields
)

clear_button.grid(row=0, column=1, padx=20)

# =====================================
# RESULT SECTION
# =====================================

result_frame = tk.Frame(
    root,
    bg="white",
    padx=40,
    pady=30
)

result_frame.pack(pady=20)

result_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 24, "bold"),
    bg="white"
)

result_label.pack(pady=10)

category_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 20, "bold"),
    bg="white"
)

category_label.pack(pady=10)

review_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 14),
    bg="white",
    fg="#333333"
)

review_label.pack(pady=10)

# =====================================
# FOOTER
# =====================================

footer = tk.Label(
    root,
    text="Python Tkinter Movie Prediction System",
    font=("Arial", 10),
    bg="#eef4ff",
    fg="#003366"
)

footer.pack(side="bottom", pady=15)

# =====================================
# RUN APP
# =====================================

root.mainloop()