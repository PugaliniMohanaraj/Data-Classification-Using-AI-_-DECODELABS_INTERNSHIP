const form = document.getElementById("predict-form");
const resultBox = document.getElementById("result");
const predictBtn = document.getElementById("predict-btn");

function setLoadingState(isLoading) {
    predictBtn.disabled = isLoading;
    predictBtn.textContent = isLoading ? "Predicting..." : "Predict";
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    resultBox.classList.remove("error");
    resultBox.textContent = "";

    const payload = {
        sepal_length: parseFloat(document.getElementById("sepal_length").value),
        sepal_width: parseFloat(document.getElementById("sepal_width").value),
        petal_length: parseFloat(document.getElementById("petal_length").value),
        petal_width: parseFloat(document.getElementById("petal_width").value),
    };

    // Basic client-side validation before API call
    const hasInvalidNumber = Object.values(payload).some((value) => Number.isNaN(value));
    if (hasInvalidNumber) {
        resultBox.classList.add("error");
        resultBox.textContent = "Please enter valid numeric values in all fields.";
        return;
    }

    setLoadingState(true);

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(payload),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction request failed.");
        }

        resultBox.textContent = `Prediction: ${data.prediction}`;
    } catch (error) {
        resultBox.classList.add("error");
        resultBox.textContent = error.message || "Something went wrong.";
    } finally {
        setLoadingState(false);
    }
});
