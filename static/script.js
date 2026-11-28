async function checkMessage() {

    const message = document.getElementById("message").value.trim();
    const result = document.getElementById("result");
    const button = document.getElementById("predictBtn");

    if (!message) {
        showResult("Please enter a message!", "error");
        return;
    }

    button.disabled = true;
    button.innerText = "Checking...";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        if (data.prediction === "Spam") {
            showResult("⚠️ This message is SPAM!", "spam");
        } else {
            showResult("✅ This message is HAM (Normal)!", "ham");
        }

    } catch (error) {
        showResult(error.message, "error");
    }

    button.disabled = false;
    button.innerText = "Check Message";
}


function showResult(message, type) {

    const result = document.getElementById("result");

    result.innerText = message;
    result.className = "result " + type;
}


function clearMessage() {

    document.getElementById("message").value = "";

    const result = document.getElementById("result");

    result.innerText = "";
    result.className = "result hidden";
}