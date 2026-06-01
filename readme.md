# NutriScan AI – Nutrition Analyzer

An AI-powered nutrition analysis tool built during a Hackday challenge and completed within a single day.

NutriScan helps users better understand the food products they consume by analyzing nutritional information, ingredient lists, sugar levels, protein content, and artificial sweeteners. The application then generates an easy-to-understand health evaluation using Google's Gemini AI.

---

## 🎥 Demo Video

**Watch the application in action:**

[▶ View Demo Video](//hackday/HackdayTrentSCREENRECORDING.mp4)

---

## 📸 Screenshots

### Event Day

![Event Day](/hackday/Hackday1.jpeg)


![Event Day](/hackday/Hackday2.jpeg)

---

## 🚀 Project Overview

NutriScan was developed during a Hackday event where the objective was to design and build a complete project within a single day.

The application allows users to enter a product or brand name and receive:

* Estimated nutritional information
* Ingredient breakdown
* Artificial sweetener detection
* Sugar level analysis
* Protein level analysis
* Health recommendations
* Fitness suitability insights

The goal is to help consumers make more informed dietary choices through an intuitive AI-powered interface.

---

## ✨ Features

### AI-Powered Nutrition Analysis

Uses Gemini 2.5 Flash to retrieve and analyze nutritional information for food products.

### Artificial Sweetener Detection

Automatically checks ingredient lists for common artificial sweeteners including:

* Aspartame
* Sucralose
* Saccharin
* Stevia
* Xylitol
* Erythritol
* Sorbitol
* Acesulfame K

### Nutrition Classification

Classifies:

* Sugar levels (Low, Moderate, High)
* Protein levels (Low, Moderate, High)

### Ingredient Breakdown

Displays ingredients in a clean and user-friendly format.

### Health Evaluation

Generates a natural-language summary discussing:

* Overall healthiness
* Sugar and calorie concerns
* Fitness suitability

---

## 🛠 Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask
* Flask-CORS

### AI Integration

* Google Gemini 2.5 Flash
* Google GenAI SDK

---

## 🏗 Application Architecture

User Input

↓

Frontend (HTML/CSS/JavaScript)

↓

Flask Backend (Python)

↓

Gemini 2.5 Flash API

↓

Nutrition Analysis Logic

↓

AI Health Evaluation

↓

Results Displayed to User

---

## 📂 Project Structure

```text
NutriScan-AI-Nutrition-Analyzer/
│
├── index.html
├── main.py
├── style.css
├── README.md
│
└── Hackday/
    ├── Hackday1.png
    ├── Hackday2.png
    └── HackdayTrentSCREENRECORDING.mp4
```

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/NutriScan-AI-Nutrition-Analyzer.git
```

### Navigate into the project

```bash
cd NutriScan-AI-Nutrition-Analyzer
```

### Install dependencies

```bash
pip install flask flask-cors google-genai
```

### Configure Gemini API Key

Set your Gemini API key as an environment variable.

### Run the application

```bash
python main.py
```

Open:

```text
http://localhost:5000
```

---

## 🎯 Challenges Solved

* Building a full-stack application within a single day
* Integrating AI-generated nutritional insights
* Parsing structured JSON responses from Gemini
* Creating a responsive and modern user interface
* Developing custom nutrition classification logic

---

## 🔮 Future Improvements

* Barcode scanning support
* Product image recognition
* Real nutrition database integration
* User accounts and saved searches
* Mobile application version
* Historical comparison between products
* Personalized dietary recommendations

---

## 👨‍💻 Author

Ali Asghar Hunaid

Built during a Hackday challenge with the goal of combining AI and nutrition to create a practical consumer focused application.
