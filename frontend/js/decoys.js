
document.addEventListener("DOMContentLoaded", async function () {
    await window.dashboardDataReady;

    const tableBody = document.getElementById("decoysTableBody");
    const searchInput = document.getElementById("decoySearch");
    const statusFilter = document.getElementById("decoyStatusFilter");
    const resultCount = document.getElementById("decoyResultCount");

    if (!tableBody || !searchInput || !statusFilter || !resultCount) {
        console.error("Decoy Assets elements not found.");
        return;
    }

    function displayDecoys() {

        const searchText = searchInput.value.toLowerCase().trim();
        const selectedStatus = statusFilter.value;

        tableBody.textContent = "";

        const filteredDecoys = decoys.filter(function (decoy) {

            const matchesSearch =
                decoy.name.toLowerCase().includes(searchText) ||
                decoy.id.toLowerCase().includes(searchText);

            const matchesStatus =
                selectedStatus === "All" ||
                decoy.status.toLowerCase() === selectedStatus.toLowerCase();

            return matchesSearch && matchesStatus;

        });

        filteredDecoys.forEach(function (decoy) {

            const row = document.createElement("tr");

            const idCell = document.createElement("td");
            idCell.textContent = decoy.id;

            const nameCell = document.createElement("td");
            nameCell.textContent = decoy.name;

            const typeCell = document.createElement("td");
            typeCell.textContent = decoy.type;

            const statusCell = document.createElement("td");

            const statusBadge = document.createElement("span");
            statusBadge.textContent = decoy.status;
            statusBadge.className =
                "decoy-status " + decoy.status.toLowerCase();

            statusCell.appendChild(statusBadge);

            row.appendChild(idCell);
            row.appendChild(nameCell);
            row.appendChild(typeCell);
            row.appendChild(statusCell);

            tableBody.appendChild(row);

        });

        resultCount.textContent =
            "Showing " + filteredDecoys.length +
            " of " + decoys.length + " decoy assets";

        if (filteredDecoys.length === 0) {

            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 4;
            cell.textContent = "No matching decoy assets found.";

            row.appendChild(cell);
            tableBody.appendChild(row);

        }

    }

    searchInput.addEventListener("input", displayDecoys);
    statusFilter.addEventListener("change", displayDecoys);

    displayDecoys();

});

