import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


df = pd.read_csv("/Users/aswanth/Documents/Data Science/ASWANTH-DS-PROJECT/winners_f1_1950_2025_v2.csv")

X = df[["continent", "grand_prix", "circuit", "team", "year"]]
y = df["winner_name"]

X_encoded = X.copy()
label_encoders = {}

for col in X_encoded.columns:
    if col == "year":
        continue 
    le = LabelEncoder()
    X_encoded[col] = le.fit_transform(X_encoded[col].astype(str))
    label_encoders[col] = le


y_encoder = LabelEncoder()
y_encoded = y_encoder.fit_transform(y)


X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y_encoded, test_size=0.2, random_state=42
)


model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(
    y_test, y_pred, labels=range(len(y_encoder.classes_)), target_names=y_encoder.classes_
))

def safe_transform(le, values, col_name):
    transformed = []
    for v in values:
        if v in le.classes_:
            transformed.append(le.transform([v])[0])
        else:
            print(f"[Warning] Unseen label '{v}' in column '{col_name}'. Available: {list(le.classes_)[:10]} ...")
            transformed.append(-1)  # placeholder for unseen
    return transformed

sample_2026 = pd.DataFrame({
    "continent": ["Europe"],
    "grand_prix": ["Great Britain"],
    "circuit": ["Silverstone Circuit"],
    "team": ["Red Bull"],  
})

for col in ["continent", "grand_prix", "circuit", "team"]:
    sample_2026[col] = safe_transform(label_encoders[col], sample_2026[col].astype(str), col)

pred_winner_encoded = model.predict(sample_2026)
pred_winner = y_encoder.inverse_transform(pred_winner_encoded)

print("Predicted 2026 Winner:", pred_winner[0])
