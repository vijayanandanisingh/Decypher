
const REMOTE_API = "https://decypher-backend-3nx6.onrender.com";

const API_BASE_URL = ["localhost", "127.0.0.1"].includes(window.location.hostname)
    ? "http://127.0.0.1:8000"
    : REMOTE_API;

window.DECYPHER_API = API_BASE_URL;

async function fetchAPI(path) {
    try {
        const response = await fetch(`${API_BASE_URL}${path}`);

        if (!response.ok) {
            throw new Error(`${path}: HTTP ${response.status}`);
        }

        const data = await response.json();
        return Array.isArray(data) ? data : [];

    } catch (error) {
        console.error("API request failed:", path, error);
        return [];
    }
}

function formatStatus(value) {
    const status = String(value || "Unknown").toLowerCase();

    if (status === "new") return "New";
    if (status === "resolved" || status === "closed") return "Resolved";
    if (status === "investigating" || status === "under investigation") {
        return "Under Investigation";
    }
    if (status === "open") return "Open";
    if (status === "recorded") return "Recorded";

    return status.charAt(0).toUpperCase() + status.slice(1);
}

function formatTime(value) {
    if (!value) return "—";

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return String(value);
    }

    return date.toLocaleTimeString("en-IN", {
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit"
    });
}

window.dashboardData = {
    alerts: [],
    stats: {
        totalDecoys: 0,
        totalEvents: 0,
        activeAlerts: 0,
        criticalIncidents: 0
    },
    weeklyActivity: {
        labels: [],
        events: []
    },
    severity: {
        labels: ["Critical", "High", "Medium"],
        values: [0, 0, 0]
    }
};

window.decoys = [];
window.events = [];
window.incidents = [];

window.dashboardDataReady = (async function () {

    const [decoyRows, eventRows, alertRows, incidentRows] =
        await Promise.all([
            fetchAPI("/decoys"),
            fetchAPI("/events"),
            fetchAPI("/alerts"),
            fetchAPI("/incidents")
        ]);

    const eventsById = new Map(
        eventRows.map(event => [String(event.id), event])
    );

    const alertIds = new Map(
        alertRows.map(alert => [
            String(alert.id),
            String(alert.alert_id || alert.id)
        ])
    );

    window.decoys = decoyRows.map(decoy => ({
        id: String(decoy.id),
        name: decoy.name,
        type: decoy.decoy_type || decoy.type || "Unknown",
        status: formatStatus(decoy.status),
        interactions: decoy.interactions || 0
    }));

    window.events = eventRows.map(event => ({
        eventId: String(event.event_id || event.id),
        decoyId: String(event.decoy_id || "—"),
        decoyName: event.decoy_name || "—",
        action: event.action || "Unknown",
        timestamp: formatTime(event.timestamp),
        status: formatStatus(event.status)
    }));

    window.dashboardData.alerts = alertRows.map(alert => {
        const linkedEvent = eventsById.get(String(alert.event_id));

        return {
            id: String(alert.alert_id || alert.id),
            decoy: linkedEvent?.decoy_name || alert.decoy_name || "—",
            event: alert.message || "Suspicious activity",
            severity: formatStatus(alert.severity),
            status: formatStatus(alert.status),
            time: formatTime(alert.timestamp)
        };
    });

    window.incidents = incidentRows.map(incident => ({
        id: `INC-${incident.id}`,
        alertId: alertIds.get(String(incident.alert_id))
            || String(incident.alert_id || "—"),
        description: incident.description || incident.title || "—",
        severity: formatStatus(incident.severity),
        status: formatStatus(incident.status)
    }));

    const severityLabels = ["Critical", "High", "Medium"];

    window.dashboardData.severity.values = severityLabels.map(
        severity => alertRows.filter(
            alert => String(alert.severity).toLowerCase() === severity.toLowerCase()
        ).length
    );

    window.dashboardData.stats = {
        totalDecoys: decoyRows.length,
        totalEvents: eventRows.length,
        activeAlerts: alertRows.filter(
            alert => String(alert.status).toLowerCase() !== "resolved"
        ).length,
        criticalIncidents: incidentRows.filter(
            incident =>
                String(incident.severity).toLowerCase() === "critical" &&
                String(incident.status).toLowerCase() !== "resolved"
        ).length
    };

    const days = Array.from({ length: 7 }, (_, index) => {
        const date = new Date();
        date.setDate(date.getDate() - (6 - index));
        date.setHours(0, 0, 0, 0);
        return date;
    });

    window.dashboardData.weeklyActivity = {
        labels: days.map(day =>
            day.toLocaleDateString("en-IN", { weekday: "short" })
        ),
        events: days.map(day => eventRows.filter(event => {
            const timestamp = new Date(event.timestamp);
            return !Number.isNaN(timestamp.getTime()) &&
                timestamp.toDateString() === day.toDateString();
        }).length)
    };

    console.log("DECYPHER live API data loaded:", {
        decoys: window.decoys.length,
        events: window.events.length,
        alerts: window.dashboardData.alerts.length,
        incidents: window.incidents.length
    });

})();
