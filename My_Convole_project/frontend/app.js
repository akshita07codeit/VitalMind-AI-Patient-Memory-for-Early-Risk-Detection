async function search() {
    const patientId = document.getElementById("patientId").value;
    const query = document.getElementById("query").value;

    const response = await fetch("http://127.0.0.1:5000/search", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            patient_id: patientId,
            query: query
        })
    });

    const data = await response.json();

    let html = `
        <h2>Total Risk: ${data.total_risk}</h2>
        <p><strong>${data.recommendation}</strong></p>
    `;

    data.evidence.forEach(e => {
        html += `
            <div class="card">
                <h3>${e.event_type} | ${e.date}</h3>
                <p>${e.text}</p>
                <p><b>Severity:</b> ${e.severity} |
                   <b>Risk:</b> ${e.risk_score}</p>
            </div>
        `;
    });

    document.getElementById("result").innerHTML = html;
}
