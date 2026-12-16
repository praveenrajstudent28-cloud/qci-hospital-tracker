let allHospitals= [];

async function loadKpis(){
    const res =await fetch("/api/kpis");
    const kpi =await res.json();

    document.getElementById("kpi-active").textContent = kpi.active_count;
    document.getElementById("kpi-blocked").textContent = `${kpi.blocked_total} (${kpi.nabh_blocked} NABH)`;
    document.getElementById("kpi-sla").textContent = `${kpi.sla_breach_pct}%`;
    document.getElementById("kpi-nc").textContent = kpi.nc_cutoff_risk;
    document.getElementById("kpi-cycle").textContent = `${kpi.avg_cycle_days} days`;
}

loadKpis();

// 2. Fetch all 17 hospitals from Python (/api/hospitals)
async function loadHospitals() {
    const res = await fetch("/api/hospitals");
    allHospitals = await res.json();
    document.getElementById("total-count").textContent=allHospitals.length;
    renderTable();
    renderCharts();
}

// 3. Filter hospitals and build the HTML table rows
function renderTable() {
    const mode = document.getElementById("filter-select").value;
    const tbody = document.getElementById("pipeline-tbody");

    const list = allHospitals.filter(h => {
        if (mode === "BLOCKED")  return h.is_blocked === 1;
        if (mode === "NABH")     return h.blocker_owner === "NABH";
        if (mode === "HOSPITAL") return h.blocker_owner === "Hospital";
        if (mode === "BREACH")   return h.sla_limit > 0 && h.days_instage > h.sla_limit;
        return true;
    });

    tbody.innerHTML = list.map(h => {
        const isDone = h.stage.startsWith("7.") || h.stage.startsWith("8.");
        const breached = h.sla_limit > 0 && h.days_instage > h.sla_limit;

        const slaHtml = h.sla_limit > 0
            ? `${h.days_instage}d / ${h.sla_limit}d ${breached ? '<span class="badge red">Breach</span>' : '<span class="badge green">OK</span>'}`
            : `${h.total_days}d total`;

        const statusHtml = h.is_blocked === 1
            ? `<span class="badge red">Blocked (${h.blocker_owner})</span> ${h.blocker_reason}`
            : `<span class="badge green">Clear</span> ${h.blocker_reason}`;

        let actionHtml = "-";
        if (!isDone && h.is_blocked === 1) {
            actionHtml = `<button class="btn btn-unblock" onclick="updateHospital(${h.id}, 'unblock')">Unblock</button>`;
        } else if (!isDone) {
            actionHtml = `<button class="btn btn-advance" onclick="updateHospital(${h.id}, 'advance')">Advance &rarr;</button>`;
        }

        return `<tr>
            <td><strong>${h.id}</strong></td>
            <td><strong>${h.name}</strong><br><small>${h.city} (${h.city_tier})</small></td>
            <td><span class="badge blue">${h.level}</span><br><small>${h.beds} beds</small></td>
            <td><strong>${h.stage}</strong></td>
            <td>${slaHtml}</td>
            <td>${statusHtml}</td>
            <td>${actionHtml}</td>
        </tr>`;
    }).join("");
}

// 4. Send POST request to Python when clicking Unblock or Advance
async function updateHospital(id, action) {
    await fetch(`/api/hospitals/${id}/${action}`, { method: "POST" });
    await loadKpis();
    await loadHospitals();
}

let stageChartObj = null;
let blockerChartObj = null;

function renderCharts(){
     const stages = [
        "1. Application", "2. License Check", "3. Pre-Assessment",
        "4. Final Assessment", "5. NC Gap Closure", "6. Committee Review",
        "7. Accredited", "8. Rejected"
    ];
    const stageCounts = stages.map(
        s => allHospitals.filter(h => h.stage === s).length
    );

    if (stageChartObj) stageChartObj.destroy();
    stageChartObj = new Chart(document.getElementById("stageChart"), {
        type: "bar",
        data: {
            labels: ["S1 App", "S2 Lic", "S3 Pre", "S4 Final", "S5 NC", "S6 Comm", "S7 Accr", "S8 Rej"],
            datasets: [{
                label: "Hospitals",
                data: stageCounts,
                backgroundColor: "#0d9488"
            }]
        }
    });

    const active = allHospitals.filter(
        h => !h.stage.startsWith("7.") && !h.stage.startsWith("8.")
    );
    const clearCount = active.filter(h => h.is_blocked === 0).length;
    const hospBlocked = active.filter(h => h.blocker_owner === "Hospital").length;
    const nabhBlocked = active.filter(h => h.blocker_owner === "NABH").length;

    if (blockerChartObj) blockerChartObj.destroy();
    blockerChartObj = new Chart(document.getElementById("blockerChart"), {
        type: "doughnut",
        data: {
            labels: ["Clear to Move", "Blocked (Hospital)", "Blocked (NABH)"],
            datasets: [{
                data: [clearCount, hospBlocked, nabhBlocked],
                backgroundColor: ["#16a34a", "#dc2626", "#d97706"]
            }]
        }
    });
}
document.getElementById("filter-select").addEventListener("change", renderTable);
loadHospitals();