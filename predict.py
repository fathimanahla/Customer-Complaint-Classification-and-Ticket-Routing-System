import joblib
from sklearn.metrics import accuracy_score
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
    "fraudulent",
    "scam",
    "unauthorized",
    "charged",
    "multiple times",
    "money deducted",
    "harassment",
    "legal",
    "stolen",
    "stole",
    "steal",
    "threat",
    "threatening",
    "fake",
    "fake account",
    "identity theft",
    "not mine",
    "hack",
    "hacked",
    "breach",
    "suspicious",
    "foreclosure",
    "lawsuit"
]

# User input
complaint = input("Enter customer complaint:\n")

# Predict category
category = model.predict([complaint])[0]

# Route department
department = routing.get(category, "General Support")

# Detect priority
priority = "Low"

for word in high_priority_words:
    if word.lower() in complaint.lower():
        priority = "High"
        break

# Display results
print("\nPredicted Category:", category)
print("Assigned Department:", department)
print("Priority Level:", priority)