
document.addEventListener("DOMContentLoaded", function () {

    const incidentSelect = document.getElementById("aiIncidentSelect");
    const analyzeButton = document.getElementById("analyzeIncidentButton");
    const aiOutput = document.getElementById("aiOutput");

    if (!incidentSelect || !analyzeButton || !aiOutput) {
        console.error("AI Intelligence elements not found.");
        return;
    }

    // DEMO ANALYSIS DATA
    const incidentAnalysis = {

        INC001: {
            title: "Repeated Login Attempts",
            risk: "HIGH",
            description:
                "Repeated login attempts were observed on the Fake Admin Portal.",
            indicators: [
                "Multiple login attempts",
                "Repeated interaction with the same decoy asset",
                "Potential credential discovery activity"
            ],
            recommendations: [
                "Review the recorded interaction history.",
                "Check for repeated activity patterns.",
                "Preserve relevant event logs for investigation."
            ]
        },

        INC002: {
            title: "Suspicious Database Access",
            risk: "CRITICAL",
            description:
                "Suspicious data access activity was recorded on the Fake Database decoy.",
            indicators: [
                "Unexpected database interaction",
                "Potential unauthorized data access attempt",
                "Interaction with a sensitive decoy asset"
            ],
            recommendations: [
                "Review the database interaction logs.",
                "Investigate the source of the recorded activity.",
                "Preserve relevant evidence for further analysis."
            ]
        },

        INC003: {
            title: "Unauthorized Document Access",
            risk: "MEDIUM",
            description:
                "An interaction with the Fake Confidential Document was recorded.",
            indicators: [
                "Unexpected document access",
                "Interaction with a confidential-themed decoy",
                "Potential information discovery behavior"
            ],
            recommendations: [
                "Review the document access event.",
                "Check whether similar interactions occurred.",
                "Monitor for additional suspicious activity."
            ]
        },

        INC004: {
            title: "Multiple Login Attempts",
            risk: "HIGH",
            description:
                "Multiple suspicious login attempts were recorded against the decoy environment.",
            indicators: [
                "Repeated authentication interactions",
                "Potential automated activity",
                "Multiple suspicious attempts"
            ],
            recommendations: [
                "Review the event timestamps and frequency.",
                "Check for activity across other decoy assets.",
                "Continue monitoring for repeated interactions."
            ]
        }

    };


    // DISPLAY ANALYSIS
    function displayAnalysis(incidentId) {

        const analysis = incidentAnalysis[incidentId];

        if (!analysis) {
            aiOutput.innerHTML = `
                <div class="ai-placeholder">
                    <h3>No Analysis Available</h3>
                    <p>Please select a valid incident.</p>
                </div>
            `;
            return;
        }

        const indicatorItems = analysis.indicators
            .map(item => `<li>${item}</li>`)
            .join("");

        const recommendationItems = analysis.recommendations
            .map(item => `<li>${item}</li>`)
            .join("");

        aiOutput.innerHTML = `

            <div class="ai-analysis-result">

                <div class="ai-demo-label">
                    DEMO ANALYSIS — NOT CONNECTED TO GEMINI
                </div>

                <div class="ai-result-heading">
                    <div>
                        <p>INCIDENT ANALYSIS</p>
                        <h3>${analysis.title}</h3>
                    </div>

                    <span class="ai-risk-badge ${analysis.risk.toLowerCase()}">
                        ${analysis.risk} RISK
                    </span>
                </div>

                <div class="ai-result-block">

                    <h4>Threat Summary</h4>
                    <p>${analysis.description}</p>

                </div>

                <div class="ai-result-block">

                    <h4>Suspicious Indicators</h4>
                    <ul>
                        ${indicatorItems}
                    </ul>

                </div>

                <div class="ai-result-block">

                    <h4>Recommended Defensive Actions</h4>
                    <ul>
                        ${recommendationItems}
                    </ul>

                </div>

                <p class="ai-disclaimer">
                    This is a simulated frontend demonstration.
                    Risk labels and recommendations are illustrative,
                    not verified threat intelligence.
                </p>

            </div>

        `;

    }


    // ANALYZE BUTTON
    analyzeButton.addEventListener("click", function () {
        console.log("ANALYZE BUTTON CLICKED");

        console.log("SELECTED INCIDENT:", incidentSelect.value);

        const selectedIncident = incidentSelect.value;

        if (!selectedIncident) {

            aiOutput.innerHTML = `
                <div class="ai-placeholder">
                    <h3>Incident Required</h3>
                    <p>Please select an incident before starting analysis.</p>
                </div>
            `;

            return;
        }

        displayAnalysis(selectedIncident);

    });

});
