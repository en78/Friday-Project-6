# 🍎 Apple Vision Pro Review Analyzer

A Python GUI application that uses the **OpenAI API** to analyze customer reviews of the Apple Vision Pro stored in a local SQLite database (`feedback.db`).  
It classifies each review as **positive**, **negative**, or **neutral**, and provides a short AI-generated explanation.

---

## Features

- Loads all reviews from a pre-existing `feedback.db` database
- Displays reviews in a scrollable GUI (built with Tkinter)
- Allows selection of any review for AI-powered sentiment analysis
- Uses OpenAI’s GPT model for natural-language understanding
- Keeps your API key secure using a `.env` file

---

## Project Structure

apple_vision_pro_feedback_analyzer/
│
├── main.py # Main Python application
├── feedback.db # SQLite database (provided)
├── .env # Local environment file (NOT uploaded)
├── .env.example # Template for your own API key
└── README.md # Project documentation

## Usage

- First, please insert your own Open API key into a .env file in the project folder before running main.py.” The .env.example file holds the variable name you may copy into the new .env file, along with your key.

- Execute the file and look through each review and its analysis in the GUI by clicking "Analyze Selected Review" on the upper right.