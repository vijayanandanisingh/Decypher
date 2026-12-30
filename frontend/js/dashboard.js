
// DECYPHER DASHBOARD CHARTS

// 1. THREAT ACTIVITY CHART
window.dashboardDataReady.then(() => {
const activityCanvas = document.getElementById("threatChart");

if (activityCanvas) {

    new Chart(activityCanvas, {
        type: "line",

        data: {
            labels: dashboardData.weeklyActivity.labels,

            datasets: [{
                label: "Security Events",
                data: dashboardData.weeklyActivity.events,

                borderColor: "#00c8ff",
                backgroundColor: "rgba(0, 200, 255, 0.12)",

                borderWidth: 2,
                fill: true,
                tension: 0.4,

                pointBackgroundColor: "#00c8ff",
                pointRadius: 4
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    display: false
                }
            },

            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        color: "#8493a6"
                    }
                },

                y: {
                    beginAtZero: true,
                    grid: {
                        color: "rgba(255,255,255,0.06)"
                    },
                    ticks: {
                        color: "#8493a6",
                        precision: 0
                    }
                }
            }
        }
    });

}


// 2. THREAT SEVERITY CHART

const severityCanvas = document.getElementById("severityChart");

if (severityCanvas) {

    new Chart(severityCanvas, {
        type: "doughnut",

        data: {
            labels: dashboardData.severity.labels,

            datasets: [{
                data: dashboardData.severity.values,

                backgroundColor: [
                    "#ff5263",
                    "#ffb547",
                    "#00c8ff"
                ],

                borderWidth: 0,
                hoverOffset: 8
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            cutout: "70%",

            plugins: {
                legend: {
                    position: "bottom",

                    labels: {
                        color: "#b5c1ce",
                        padding: 18,
                        usePointStyle: true
                    }
                }
            }
        }
    });

}
});