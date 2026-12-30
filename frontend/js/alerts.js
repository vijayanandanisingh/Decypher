
document.addEventListener("DOMContentLoaded", async function () {
    await window.dashboardDataReady;

    const tableBody = document.getElementById("alertsTableBody");
    const searchInput = document.getElementById("alertSearch");
    const severityFilter = document.getElementById("alertSeverityFilter");
    const resultCount = document.getElementById("alertResultCount");

    if (!tableBody || !searchInput || !severityFilter || !resultCount) {
        console.error("Security Alerts elements not found.");
        return;
    }

    // Use alert data from data.js
    const alerts = dashboardData.alerts.map(function (alert) {
        return { ...alert };
    });

    function displayAlerts() {

        const searchText = searchInput.value.toLowerCase().trim();
        const selectedSeverity = severityFilter.value;

        tableBody.textContent = "";

        const filteredAlerts = alerts.filter(function (alert) {

            const matchesSearch =
                alert.id.toLowerCase().includes(searchText) ||
                alert.decoy.toLowerCase().includes(searchText) ||
                alert.event.toLowerCase().includes(searchText);

            const matchesSeverity =
                selectedSeverity === "All" ||
                alert.severity.toLowerCase() === selectedSeverity.toLowerCase();

            return matchesSearch && matchesSeverity;
        });

        filteredAlerts.forEach(function (alert) {

            const row = document.createElement("tr");

            // Alert ID
            const idCell = document.createElement("td");
            idCell.textContent = alert.id;
            row.appendChild(idCell);

            // Decoy asset
            const decoyCell = document.createElement("td");
            decoyCell.textContent = alert.decoy;
            row.appendChild(decoyCell);

            // Event type
            const eventCell = document.createElement("td");
            eventCell.textContent = alert.event;
            row.appendChild(eventCell);

            // Severity
            const severityCell = document.createElement("td");
            const severityBadge = document.createElement("span");

            severityBadge.textContent = alert.severity.toUpperCase();
            severityBadge.className =
                "severity-badge " + alert.severity.toLowerCase();

            severityCell.appendChild(severityBadge);
            row.appendChild(severityCell);

            // Status dropdown
            const statusCell = document.createElement("td");
            const statusSelect = document.createElement("select");

            statusSelect.className = "alert-status-select";

            const statuses = [
                "New",
                "Under Investigation",
                "Resolved"
            ];

            statuses.forEach(function (status) {

                const option = document.createElement("option");
                option.value = status;
                option.textContent = status;

                if (alert.status === status) {
                    option.selected = true;
                }

                statusSelect.appendChild(option);
            });

            statusSelect.addEventListener("change", function () {
                alert.status = statusSelect.value;
                updateStatusStyle(statusSelect);
            });

            updateStatusStyle(statusSelect);

            statusCell.appendChild(statusSelect);
            row.appendChild(statusCell);

            // Timestamp
            const timeCell = document.createElement("td");
            timeCell.textContent = alert.time;
            row.appendChild(timeCell);

            tableBody.appendChild(row);
        });

        resultCount.textContent =
            "Showing " + filteredAlerts.length +
            " of " + alerts.length + " alerts";

        if (filteredAlerts.length === 0) {

            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 6;
            cell.textContent = "No matching alerts found.";

            row.appendChild(cell);
            tableBody.appendChild(row);
        }
    }

    function updateStatusStyle(select) {

        select.classList.remove("new", "investigating", "resolved");

        if (select.value === "New") {
            select.classList.add("new");
        } else if (select.value === "Under Investigation") {
            select.classList.add("investigating");
        } else if (select.value === "Resolved") {
            select.classList.add("resolved");
        }
    }

    searchInput.addEventListener("input", displayAlerts);
    severityFilter.addEventListener("change", displayAlerts);

    displayAlerts();

});
