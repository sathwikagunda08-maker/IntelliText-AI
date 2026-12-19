
async function processText(action) {
    const input = document.getElementById("userInput");
    const response = document.getElementById("response");

    const text = input.value;

    if (text.trim() === "") {
        response.innerText = "Please enter some text first.";
        return;
    }

    response.innerText = "AI is thinking...";

    try {
        const result = await fetch("/process", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text,
                action: action
            })
        });

        const data = await result.json();

        if (!result.ok) {
            throw new Error(data.response || "Something went wrong.");
        }

        response.innerText = data.response;

    } catch (error) {
        response.innerText = "Error: " + error.message;
    }
}

function sendMessage() {
    processText("chat");
}

function summarizeText() {
    processText("summarize");
}

function correctGrammar() {
    processText("grammar");
}

function rewriteText() {
    processText("rewrite");
}
