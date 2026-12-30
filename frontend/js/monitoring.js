
document.addEventListener("DOMContentLoaded", function () {

    const tableBody = document.getElementById("eventsTableBody");
    const searchInput = document.getElementById("eventSearch");
    const statusFilter = document.getElementById("eventStatusFilter");
    const resultCount = document.getElementById("eventResultCount");

    if (!tableBody || !searchInput || !statusFilter || !resultCount) {
        console.error("Live Monitoring elements not found.");
        return;
    }

    // DEMO EVENT DATA
    const events = [
        {
            eventId: "EVT001",
            decoyId: "DEC001",
            decoyName: "Fake Admin Portal",
            action: "Login Attempt",
            timestamp: "18:30:12",
            status: "Recorded"
        },
        {
            eventId: "EVT002",
            decoyId: "DEC002",
            decoyName: "Fake Confidential Document",
            action: "Document Access",
            timestamp: "18:25:08",
            status: "Recorded"
        },
        {
            eventId: "EVT003",
            decoyId: "DEC003",
            decoyName: "Fake Database",
            action: "Database Query",
            timestamp: "18:20:44",
            status: "Recorded"
        },
        {
            eventId: "EVT004",
            decoyId: "DEC001",
            decoyName: "Fake Admin Portal",
            action: "Multiple Login Attempts",
            timestamp: "18:15:30",
            status: "Recorded"
        },
        {
            eventId: "EVT005",
            decoyId: "DEC003",
            decoyName: "Fake Database",
            action: "Data Access",
            timestamp: "18:10:18",
            status: "Recorded"
        }
    ];

    function displayEvents() {

        const searchText = searchInput.value.toLowerCase().trim();
        const selectedStatus = statusFilter.value;

        tableBody.textContent = "";

        const filteredEvents = events.filter(function (event) {

            const matchesSearch =
                event.eventId.toLowerCase().includes(searchText) ||
                event.decoyId.toLowerCase().includes(searchText) ||
                event.decoyName.toLowerCase().includes(searchText) ||
                event.action.toLowerCase().includes(searchText);

            const matchesStatus =
                selectedStatus === "All" ||
                event.status === selectedStatus;

            return matchesSearch && matchesStatus;
        });

        filteredEvents.forEach(function (event) {

            const row = document.createElement("tr");

            const values = [
                event.eventId,
                event.decoyId,
                event.decoyName,
                event.action,
                event.timestamp
            ];

            values.forEach(function (value) {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            const statusCell = document.createElement("td");
            const statusBadge = document.createElement("span");

            statusBadge.textContent = event.status;
            statusBadge.className = "event-status";

            statusCell.appendChild(statusBadge);
            row.appendChild(statusCell);

            tableBody.appendChild(row);
        });

        resultCount.textContent =
            "Showing " + filteredEvents.length +
            " of " + events.length + " events";

        if (filteredEvents.length === 0) {

            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 6;
            cell.textContent = "No matching events found.";

            row.appendChild(cell);
            tableBody.appendChild(row);
        }
    }

    searchInput.addEventListener("input", displayEvents);
    statusFilter.addEventListener("change", displayEvents);

    displayEvents();

});
