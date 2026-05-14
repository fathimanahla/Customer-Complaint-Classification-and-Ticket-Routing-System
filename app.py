from flask import Flask, render_template, request
import joblib


app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")

# Ticket routing dictionary
routing = {
    "Credit reporting": "Credit Bureau Department",
    "Debt collection": "Debt Resolution Team",
    "Mortgage": "Mortgage Department",
    "Credit card": "Card Services Team",
    "Bank account or service": "Banking Support Team"
}

# Priority keywords
high_priority_words = [
    "fraud",
    "scam",
    "money deducted",
    "unauthorized",
    "harassment",
    "legal"
]

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    department = None
    priority = None
    complaint = ""

    if request.method == "POST":

        # Get user complaint
        complaint = request.form["complaint"]

        # Predict category
        prediction = model.predict([complaint])[0]

        # Route department
        department = routing.get(prediction, "General Support")

        # Detect priority
        priority = "Low"

        for word in high_priority_words:
            if word.lower() in complaint.lower():
                priority = "High"
                break

    return render_template(
        "index.html",
        prediction=prediction,
        department=department,
        priority=priority,
        complaint=complaint
    )

if __name__ == "__main__":
    app.run(debug=True)
    