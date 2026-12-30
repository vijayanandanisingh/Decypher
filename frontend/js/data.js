window.decoys = [
    {
        id: "DEC001",
        name: "Fake Admin Portal",
        type: "Admin Portal",
        status: "Active",
        interactions: 12
    },
    {
        id: "DEC002",
        name: "Fake Confidential Document",
        type: "Document",
        status: "Active",
        interactions: 8
    },
    {
        id: "DEC003",
        name: "Fake Database",
        type: "Database",
        status: "Active",
        interactions: 5
    }
];

window.dashboardData = {

    stats: {
        totalDecoys: 3,
        totalEvents: 128,
        activeAlerts: 12,
        criticalIncidents: 3
    },

    weeklyActivity: {
        labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        events: [12, 19, 14, 25, 18, 28, 12]
    },

    severity: {
        labels: ["Critical", "High", "Medium"],
        values: [3, 5, 4]
    },

    alerts: [
        {
            id: "ALT001",
            decoy: "Fake Admin Portal",
            event: "Login Attempt",
            severity: "High",
            status: "Under Investigation",
            time: "18:30:12"
        },
        {
            id: "ALT002",
            decoy: "Fake Database",
            event: "Data Access",
            severity: "Critical",
            status: "New",
            time: "17:45:08"
        },
        {
            id: "ALT003",
            decoy: "Fake Confidential Document",
            event: "Document Access",
            severity: "Medium",
            status: "Resolved",
            time: "16:20:44"
        },
        {
            id: "ALT004",
            decoy: "Fake Admin Portal",
            event: "Multiple Login Attempts",
            severity: "High",
            status: "Under Investigation",
            time: "15:12:30"
        },
        {
            id: "ALT005",
            decoy: "Fake Database",
            event: "Database Query",
            severity: "Critical",
            status: "New",
            time: "14:05:18"
        }
    ]

};

console.log("DATA FILE LOADED:", typeof dashboardData);