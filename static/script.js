const form = document.getElementById("calculator-form");
const result = document.getElementById("result");
const error = document.getElementById("error");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    error.textContent = "";
    result.textContent = "Result: --";

    const operand1 = Number(
        document.getElementById("operand1").value
    );

    const operand2 = Number(
        document.getElementById("operand2").value
    );

    const operation =
        document.getElementById("operation").value;

    if (!Number.isFinite(operand1) ||
        !Number.isFinite(operand2)) {

        error.textContent = "Enter valid numbers.";
        return;
    }

    if (operation === "divide" && operand2 === 0) {
        error.textContent = "Cannot divide by zero.";
        return;
         }
    if (operation === "modulus" && operand2 === 0) {
    error.textContent = "Cannot perform modulus by zero.";
    return;
    }

    try {

        const response = await fetch("/calculate", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                operand1,
                operand2,
                operation
            })
        });

        const data = await response.json();

        if (!response.ok) {
            error.textContent =
                typeof data.detail === "string"
                    ? data.detail
                    : "Invalid calculation.";
            return;
        }

        result.textContent = `Result: ${data.result}`;

        await loadHistory();

    } catch (err) {
        error.textContent = "Unable to connect to server.";
    }
});


async function loadHistory() {

    try {

        const response = await fetch("/history");

        if (!response.ok) {
            throw new Error("Unable to load history.");
        }

        const data = await response.json();

        const history = document.getElementById("history");

        history.replaceChildren();

        data.forEach(item => {

            const row = document.createElement("tr");

            [
                item.operand1,
                item.operation,
                item.operand2,
                item.result
            ].forEach(value => {

                const cell = document.createElement("td");

                cell.textContent = value;
                row.appendChild(cell);
            });

            history.appendChild(row);
        });

    } catch (err) {
        error.textContent = "Unable to load history.";
    }
}

loadHistory();