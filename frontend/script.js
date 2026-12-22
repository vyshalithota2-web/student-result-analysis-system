document.getElementById("resultForm")
.addEventListener("submit", async function(event) {

    event.preventDefault();

    const name = document.getElementById("name").value;

    const marks = [
        Number(document.getElementById("maths").value),
        Number(document.getElementById("science").value),
        Number(document.getElementById("social").value),
        Number(document.getElementById("ai").value),
        Number(document.getElementById("physics").value)
    ];

    const result = document.getElementById("result");

    try {
        const response = await fetch("/calculate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ name, marks })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        result.textContent = "";

        const details = [
            "Student Name: " + data.name,
            "Total Marks: " + data.total + "/500",
            "Percentage: " + data.percentage + "%",
            "Grade: " + data.grade,
            "Result: " + data.status
        ];

        details.forEach(function(detail) {
            const line = document.createElement("div");
            line.textContent = detail;
            result.appendChild(line);
        });

    } catch (error) {
        result.textContent = error.message;
    }
});