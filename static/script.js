async function getMessage() {
    const res = await fetch("/api/message");
    const data = await res.json();
    document.getElementById("message").innerText = data.message;
}

async function incrementCounter() {
    const res = await fetch("/api/increment", {
        method: "POST"
    });
    const data = await res.json();
    document.getElementById("counter").innerText = data.counter;
}

async function submitName() {
    const name = document.getElementById("nameInput").value;

    const res = await fetch("/api/submit", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name: name })
    });

    const data = await res.json();
    document.getElementById("response").innerText = data.response;
}