import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from openai import OpenAI
import threading
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

DB_PATH = "feedback.db"

# ============ FUNCTIONS ============

def fetch_reviews():
    """Fetch all reviews from the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, review_text FROM reviews")
    reviews = cursor.fetchall()
    conn.close()
    return reviews


def analyze_review(review_text):
    """Send review text to OpenAI for sentiment analysis."""
    prompt = f"Classify the following review about the Apple Vision Pro as positive, negative, or neutral. Explain briefly:\n\n{review_text}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that analyzes customer feedback."},
            {"role": "user", "content": prompt}
        ],
    )

    return response.choices[0].message.content.strip()


def analyze_selected_review():
    """Analyze the currently selected review."""
    selected_item = tree.focus()
    if not selected_item:
        messagebox.showwarning("No selection", "Please select a review to analyze.")
        return

    review_id = tree.item(selected_item)["values"][0]
    review_text = tree.item(selected_item)["values"][1]

    analysis_text.set("Analyzing... please wait ⏳")

    def run_analysis():
        try:
            result = analyze_review(review_text)
            analysis_text.set(result)
        except Exception as e:
            analysis_text.set(f"Error: {e}")

    threading.Thread(target=run_analysis).start()


# ============ GUI SETUP ============

root = tk.Tk()
root.title("Apple Vision Pro Review Analyzer")
root.geometry("1000x600")

# Frames
left_frame = ttk.Frame(root, padding=10)
left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

right_frame = ttk.Frame(root, padding=10)
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# Title
title_label = ttk.Label(left_frame, text="📋 Reviews", font=("Arial", 16, "bold"))
title_label.pack(pady=5)

# Treeview for reviews
columns = ("ID", "Review")
tree = ttk.Treeview(left_frame, columns=columns, show="headings", height=20)
tree.heading("ID", text="ID")
tree.heading("Review", text="Review Text")
tree.column("ID", width=50)
tree.column("Review", width=500)

# Scrollbars
scrollbar_y = ttk.Scrollbar(left_frame, orient="vertical", command=tree.yview)
scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
tree.configure(yscrollcommand=scrollbar_y.set)
tree.pack(fill=tk.BOTH, expand=True)

# Fetch and insert reviews
reviews = fetch_reviews()
for r in reviews:
    tree.insert("", tk.END, values=r)

# Analyze Button
analyze_button = ttk.Button(right_frame, text="Analyze Selected Review", command=analyze_selected_review)
analyze_button.pack(pady=10)

# Analysis Display
ttk.Label(right_frame, text="🧠 Analysis Result:", font=("Arial", 14, "bold")).pack(pady=5)
analysis_text = tk.StringVar()
analysis_label = ttk.Label(right_frame, textvariable=analysis_text, wraplength=400, justify="left")
analysis_label.pack(pady=10, fill=tk.BOTH, expand=True)

root.mainloop()
