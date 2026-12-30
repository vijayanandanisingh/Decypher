
document.addEventListener("DOMContentLoaded", async function () {
    await window.dashboardDataReady;

    const tableBody = document.getElementById("incidentsTableBody");
    const searchInput = document.getElementById("incidentSearch");
    const statusFilter = document.getElementById("incidentStatusFilter");
    const resultCount = document.getElementById("incidentResultCount");

    if (!tableBody || !searchInput || !statusFilter || !resultCount) {
        console.error("Incident Management elements not found.");
        return;
    }

    // DEMO INCIDENT DATA
    const incidents = [
        {
            id: "INC001",
            alertId: "ALT001",
            description: "Repeated login attempts detected on the fake admin portal.",
            severity: "High",
            status: "Investigating"
        },
        {
            id: "INC002",
            alertId: "ALT002",
            description: "Suspicious data access detected on the fake database.",
            severity: "Critical",
            status: "Open"
        },
        {
            id: "INC003",
            alertId: "ALT003",
            description: "Unauthorized document access detected.",
            severity: "Medium",
            status: "Resolved"
        },
        {
            id: "INC004",
            alertId: "ALT004",
            description: "Multiple suspicious login attempts detected.",
            severity: "High",
            status: "Open"
        }
    ];

    function displayIncidents() {

        const searchText = searchInput.value.toLowerCase().trim();
        const selectedStatus = statusFilter.value;

        tableBody.textContent = "";

        const filteredIncidents = incidents.filter(function (incident) {

            const matchesSearch =
                incident.id.toLowerCase().includes(searchText) ||
                incident.alertId.toLowerCase().includes(searchText) ||
                incident.description.toLowerCase().includes(searchText);

            const matchesStatus =
                selectedStatus === "All" ||
                incident.status === selectedStatus;

            return matchesSearch && matchesStatus;
        });

        filteredIncidents.forEach(function (incident) {

            const row = document.createElement("tr");

            // Incident ID
            const idCell = document.createElement("td");
            idCell.textContent = incident.id;
            row.appendChild(idCell);

            // Related Alert ID
            const alertCell = document.createElement("td");
            alertCell.textContent = incident.alertId;
            row.appendChild(alertCell);

            // Description
            const descriptionCell = document.createElement("td");
            descriptionCell.textContent = incident.description;
            row.appendChild(descriptionCell);

            // Severity
            const severityCell = document.createElement("td");
            const severityBadge = document.createElement("span");

            severityBadge.textContent = incident.severity.toUpperCase();
            severityBadge.className =
                "severity-badge " + incident.severity.toLowerCase();

            severityCell.appendChild(severityBadge);
            row.appendChild(severityCell);

            // Status dropdown
            const statusCell = document.createElement("td");
            const statusSelect = document.createElement("select");

            statusSelect.className = "incident-status-select";

            const statuses = [
                "Open",
                "Investigating",
                "Resolved"
            ];

            statuses.forEach(function (status) {

                const option = document.createElement("option");
                option.value = status;
                option.textContent = status;

                if (incident.status === status) {
                    option.selected = true;
                }

                statusSelect.appendChild(option);
            });

            statusSelect.addEventListener("change", function () {
                incident.status = statusSelect.value;
                updateStatusStyle(statusSelect);
            });

            updateStatusStyle(statusSelect);

            statusCell.appendChild(statusSelect);
            row.appendChild(statusCell);

            tableBody.appendChild(row);
        });

        resultCount.textContent =
            "Showing " + filteredIncidents.length +
            " of " + incidents.length + " incidents";

        if (filteredIncidents.length === 0) {

            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 5;
            cell.textContent = "No matching incidents found.";

            row.appendChild(cell);
            tableBody.appendChild(row);
        }
    }

    function updateStatusStyle(select) {

        select.classList.remove("open", "investigating", "resolved");

        if (select.value === "Open") {
            select.classList.add("open");
        } else if (select.value === "Investigating") {
            select.classList.add("investigating");
        } else if (select.value === "Resolved") {
            select.classList.add("resolved");
        }
    }

    searchInput.addEventListener("input", displayIncidents);
    statusFilter.addEventListener("change", displayIncidents);

    displayIncidents();

});
