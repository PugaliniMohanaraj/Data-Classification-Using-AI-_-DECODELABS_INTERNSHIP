from flask import Flask, jsonify, render_template, request
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

app = Flask(__name__)

scaler = None
model = None
class_names = None


def train_model():
    "Load Iris dataset, preprocess data, train KNN model, and print evaluation."
    global scaler, model, class_names

    iris = load_iris()
    X = iris.data
    y = iris.target
    class_names = iris.target_names

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train_scaled, y_train)

    y_pred = model.predict(X_test_scaled)

    print("Model trained successfully!")
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=class_names))


def validate_and_extract_features(payload):
    "Validate JSON input and return feature values."
    required_fields = [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width"
    ]

    if not isinstance(payload, dict):
        return None, "Request body must be valid JSON."

    missing_fields = [field for field in required_fields if field not in payload]
    if missing_fields:
        return None, f"Missing field(s): {', '.join(missing_fields)}"

    features = []

    for field in required_fields:
        try:
            value = float(payload[field])
        except (TypeError, ValueError):
            return None, f"Field '{field}' must be a number."

        if value <= 0:
            return None, f"Field '{field}' must be greater than 0."

        features.append(value)

    return features, None


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True)

    features, error = validate_and_extract_features(payload)

    if error:
        return jsonify({"error": error}), 400

    scaled_features = scaler.transform([features])
    predicted_index = int(model.predict(scaled_features)[0])
    predicted_name = class_names[predicted_index].capitalize()

    return jsonify({
        "prediction": f"Iris {predicted_name}"
    })


# Train model before server starts
train_model()

if __name__ == "__main__":
    app.run(debug=True)