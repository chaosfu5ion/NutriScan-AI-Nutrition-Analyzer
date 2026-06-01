from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from google import genai
import json
import re

app = Flask(__name__, static_folder=".")
CORS(app)

# Reads GEMINI_API_KEY from your environment automatically
client = genai.Client()

# ---- Artificial Sweetener list ----
ARTIFICIAL_SWEETENERS = [
    "aspartame", "sucralose", "saccharin", "acesulfame k",
    "stevia", "sorbitol", "xylitol", "erythritol"
]

# ---- Analyze sugar & protein levels ----
def analyze_nutrition(data):
    try:
        sugar = int(str(data.get("sugar", "0")).replace("g", "").strip())
    except:
        sugar = 0
    try:
        protein = int(str(data.get("protein", "0")).replace("g", "").strip())
    except:
        protein = 0

    result = {}

    if sugar > 25:
        result["sugar"] = "High"
    elif sugar > 10:
        result["sugar"] = "Moderate"
    else:
        result["sugar"] = "Low"

    if protein >= 10:
        result["protein"] = "High"
    elif protein >= 5:
        result["protein"] = "Moderate"
    else:
        result["protein"] = "Low"

    return result

# ---- Checks for artificial sweeteners in ingredients ----
def sugar_type(ingredients):
    for item in ingredients:
        if any(s in item.lower() for s in ARTIFICIAL_SWEETENERS):
            return "Artificial Sweetener"
    return "Natural Sugar"

# ---- Serving index.html at root ----
@app.route("/")
def index():
    return send_from_directory(".", "index.html")

# ── Main endpoint called by the frontend ──────────────────
@app.route("/analyze", methods=["POST"])
def analyze():
    body  = request.get_json()
    brand = body.get("brand", "").strip()

    if not brand:
        return jsonify({"error": "No brand name provided."}), 400

    # Step 1: Asking Gemini to return nutrition data as a JSON
    data_prompt = f"""
You are a nutrition database assistant.
For the product "{brand}", provide estimated nutritional facts for a standard serving size.

Respond ONLY with a valid JSON object — no markdown, no explanation, no code fences.
Use exactly these keys:
{{
  "name": "<full product name>",
  "serving_size": "<e.g. 330ml or 100g>",
  "calories": "<amount>kcal",
  "sugar": "<amount>g",
  "protein": "<amount>g",
  "fat": "<amount>g",
  "carbs": "<amount>g",
  "sodium": "<amount>mg",
  "ingredients": ["<ingredient1>", "<ingredient2>"]
}}
If the product is unknown, make a reasonable estimate based on similar products or else output that you simply dont have enough information.
"""

    data_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=data_prompt
    )

    # Stripping any accidental markdown fences and parse JSON
    raw = data_response.text.strip()
    raw = re.sub(r"```json|```", "", raw).strip()

    try:
        nutrition_data = json.loads(raw)
    except json.JSONDecodeError:
        return jsonify({"error": "Could not parse nutrition data. Try a more specific brand name."}), 500

    # Step 2: Running my original analysis logic regarding sweetners
    analysis    = analyze_nutrition(nutrition_data)
    sweetener   = sugar_type(nutrition_data.get("ingredients", []))

    # Step 3: Asking Gemini for the health summary using my original prompt style
    analysis_prompt = f"""
Product: {nutrition_data['name']}
Serving Size: {nutrition_data.get('serving_size', 'standard')}
Calories: {nutrition_data.get('calories', 'N/A')}
Sugar: {nutrition_data['sugar']} ({analysis['sugar']})
Protein: {nutrition_data['protein']} ({analysis['protein']})
Fat: {nutrition_data.get('fat', 'N/A')}
Carbs: {nutrition_data.get('carbs', 'N/A')}
Sodium: {nutrition_data.get('sodium', 'N/A')}
Sweetener type: {sweetener}
Ingredients: {nutrition_data.get('ingredients', [])}

Explain in 3 short bullet points:
- Is this healthy overall?
- What are the risks of the sugar/calorie level?
- Is it good for fitness goals?
Keep it conversational, honest, and user-friendly. Use plain text, no markdown.
"""

    health_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=analysis_prompt
    )

    # Step 4: Return everything to the frontend
    return jsonify({
        "name":           nutrition_data["name"],
        "serving_size":   nutrition_data.get("serving_size", "N/A"),
        "calories":       nutrition_data.get("calories", "N/A"),
        "sugar":          nutrition_data["sugar"],
        "sugar_level":    analysis["sugar"],
        "protein":        nutrition_data["protein"],
        "protein_level":  analysis["protein"],
        "fat":            nutrition_data.get("fat", "N/A"),
        "carbs":          nutrition_data.get("carbs", "N/A"),
        "sodium":         nutrition_data.get("sodium", "N/A"),
        "sweetener_type": sweetener,
        "ingredients":    nutrition_data.get("ingredients", []),
        "health_summary": health_response.text.strip()
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)