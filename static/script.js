const form = document.getElementById("emailForm");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const data = {

        recipient: document.getElementById("recipient").value,

        type: document.getElementById("type").value,

        tone: document.getElementById("tone").value,

        purpose: document.getElementById("purpose").value

    };

    document.getElementById("output").value = "Generating...";

    const response = await fetch("/generate", {

        method: "POST",

        headers: {

            "Content-Type": "application/json"

        },

        body: JSON.stringify(data)

    });

    const result = await response.json();

    document.getElementById("output").value = result.email;

});