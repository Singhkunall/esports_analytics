/**
 * E-sports Analytics Interactive Dashboard Application Logic (app.js)
 */

document.addEventListener('DOMContentLoaded', () => {
    // -------------------------------------------------------------------------
    // Datasets (Loaded from project KPIs & SQL datasets)
    // -------------------------------------------------------------------------
    const teamsData = [
        { rank: 1, name: "Sentinels", tag: "SEN", region: "NA", matches: 14, wins: 12, winRate: 85.71, status: "Dominant" },
        { rank: 2, name: "Fnatic", tag: "FNC", region: "EU", matches: 12, wins: 9, winRate: 75.00, status: "High Tier" },
        { rank: 3, name: "Paper Rex", tag: "PRX", region: "APAC", matches: 14, wins: 10, winRate: 71.43, status: "High Tier" },
        { rank: 4, name: "G2 Esports", tag: "G2", region: "NA", matches: 10, wins: 6, winRate: 60.00, status: "Contender" },
        { rank: 5, name: "Natus Vincere", tag: "NAVI", region: "EU", matches: 8, wins: 4, winRate: 50.00, status: "Contender" },
        { rank: 6, name: "DRX Esports", tag: "DRX", region: "APAC", matches: 10, wins: 5, winRate: 50.00, status: "Contender" },
        { rank: 7, name: "Team Liquid", tag: "TL", region: "EU", matches: 10, wins: 4, winRate: 40.00, status: "Developing" },
        { rank: 8, name: "Cloud9", tag: "C9", region: "NA", matches: 8, wins: 3, winRate: 37.50, status: "Developing" },
        { rank: 9, name: "LOUD Esports", tag: "LOUD", region: "LATAM", matches: 8, wins: 3, winRate: 37.50, status: "Developing" },
        { rank: 10, name: "T1 Gaming", tag: "T1", region: "APAC", matches: 6, wins: 2, winRate: 33.33, status: "Developing" }
    ];

    const playersData = [
        { name: "TenZ", team: "Sentinels", role: "Duelist", kda: 3.10, dpm: 122.5, mvps: 15, tier: "S-Tier (Elite)" },
        { name: "Derke", team: "Fnatic", role: "Duelist", kda: 2.85, dpm: 110.2, mvps: 12, tier: "S-Tier (Elite)" },
        { name: "something", team: "Paper Rex", role: "Duelist", kda: 2.75, dpm: 105.8, mvps: 11, tier: "S-Tier (Elite)" },
        { name: "leaf", team: "G2 Esports", role: "Duelist", kda: 2.60, dpm: 98.4, mvps: 9, tier: "S-Tier (Elite)" },
        { name: "zekken", team: "Sentinels", role: "Duelist", kda: 2.55, dpm: 94.6, mvps: 8, tier: "A-Tier (High)" },
        { name: "Chronicle", team: "Fnatic", role: "Initiator", kda: 2.45, dpm: 88.0, mvps: 7, tier: "A-Tier (High)" },
        { name: "Less", team: "LOUD", role: "Sentinel", kda: 2.40, dpm: 85.2, mvps: 7, tier: "A-Tier (High)" },
        { name: "f0rsakeN", team: "Paper Rex", role: "Flex", kda: 2.35, dpm: 82.5, mvps: 6, tier: "A-Tier (High)" },
        { name: "Jamppi", team: "Team Liquid", role: "Initiator", kda: 2.10, dpm: 75.0, mvps: 4, tier: "B-Tier (Average)" },
        { name: "BuZz", team: "DRX Esports", role: "Duelist", kda: 1.95, dpm: 71.4, mvps: 4, tier: "B-Tier (Average)" }
    ];

    const monthlyTrendData = {
        months: ['Jan 2025', 'Feb 2025', 'Mar 2025', 'Apr 2025', 'May 2025', 'Jun 2025', 'Jul 2025', 'Aug 2025'],
        matches: [5, 9, 7, 9, 4, 5, 4, 8]
    };

    const roleDistData = {
        roles: ['Duelist', 'Initiator', 'Controller', 'Sentinel', 'Flex'],
        counts: [16, 16, 12, 5, 3]
    };

    const durationHistData = {
        bins: ['35-45m', '45-55m', '55-65m', '65-75m', '75-85m', '85m+'],
        counts: [8, 18, 14, 6, 3, 2]
    };

    // -------------------------------------------------------------------------
    // Chart 1: Bar Chart - Top Teams by Victories & Win Rate %
    // -------------------------------------------------------------------------
    const ctx1 = document.getElementById('topTeamsChart').getContext('2d');
    const topTeamsChart = new Chart(ctx1, {
        type: 'bar',
        data: {
            labels: teamsData.slice(0, 7).map(t => t.name),
            datasets: [{
                label: 'Victories (Wins)',
                data: teamsData.slice(0, 7).map(t => t.wins),
                backgroundColor: 'rgba(0, 242, 254, 0.75)',
                borderColor: '#00f2fe',
                borderWidth: 1,
                borderRadius: 6
            }, {
                label: 'Win Rate %',
                data: teamsData.slice(0, 7).map(t => t.winRate),
                backgroundColor: 'rgba(157, 78, 221, 0.75)',
                borderColor: '#9d4edd',
                borderWidth: 1,
                borderRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { labels: { color: '#94a3b8', font: { family: 'Inter' } } }
            },
            scales: {
                x: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } },
                y: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } }
            }
        }
    });

    // -------------------------------------------------------------------------
    // Chart 2: Area / Line Chart - Monthly Match Volume
    // -------------------------------------------------------------------------
    const ctx2 = document.getElementById('monthlyTrendChart').getContext('2d');
    const monthlyTrendChart = new Chart(ctx2, {
        type: 'line',
        data: {
            labels: monthlyTrendData.months,
            datasets: [{
                label: 'Matches Played',
                data: monthlyTrendData.matches,
                borderColor: '#00e676',
                backgroundColor: 'rgba(0, 230, 118, 0.15)',
                fill: true,
                tension: 0.4,
                pointRadius: 5,
                pointBackgroundColor: '#00e676'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { labels: { color: '#94a3b8' } }
            },
            scales: {
                x: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } },
                y: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } }
            }
        }
    });

    // -------------------------------------------------------------------------
    // Chart 3: Doughnut Chart - Role Breakdown
    // -------------------------------------------------------------------------
    const ctx3 = document.getElementById('roleDistChart').getContext('2d');
    const roleDistChart = new Chart(ctx3, {
        type: 'doughnut',
        data: {
            labels: roleDistData.roles,
            datasets: [{
                data: roleDistData.counts,
                backgroundColor: ['#00f2fe', '#9d4edd', '#00e676', '#ffb703', '#ff0055'],
                borderWidth: 2,
                borderColor: '#141b2d'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'right', labels: { color: '#94a3b8' } }
            }
        }
    });

    // -------------------------------------------------------------------------
    // Chart 4: Scatter Plot - Combat Efficiency (Kills vs Damage)
    // -------------------------------------------------------------------------
    const ctx4 = document.getElementById('combatScatterChart').getContext('2d');
    const combatScatterChart = new Chart(ctx4, {
        type: 'scatter',
        data: {
            datasets: [{
                label: 'Player Matches (Kills vs Damage)',
                data: [
                    { x: 3850, y: 24 }, { x: 4100, y: 26 }, { x: 4450, y: 28 },
                    { x: 5200, y: 32 }, { x: 5800, y: 35 }, { x: 6500, y: 40 },
                    { x: 4900, y: 30 }, { x: 4150, y: 26 }, { x: 5000, y: 31 },
                    { x: 6800, y: 42 }
                ],
                backgroundColor: '#ffb703',
                pointRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { labels: { color: '#94a3b8' } }
            },
            scales: {
                x: { title: { display: true, text: 'Damage Dealt (HP)', color: '#94a3b8' }, ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } },
                y: { title: { display: true, text: 'Kills', color: '#94a3b8' }, ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } }
            }
        }
    });

    // -------------------------------------------------------------------------
    // Chart 5: Duration Histogram
    // -------------------------------------------------------------------------
    const ctx5 = document.getElementById('durationHistChart').getContext('2d');
    const durationHistChart = new Chart(ctx5, {
        type: 'bar',
        data: {
            labels: durationHistData.bins,
            datasets: [{
                label: 'Number of Matches',
                data: durationHistData.counts,
                backgroundColor: 'rgba(157, 78, 221, 0.75)',
                borderColor: '#9d4edd',
                borderWidth: 1,
                borderRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { labels: { color: '#94a3b8' } }
            },
            scales: {
                x: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } },
                y: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } }
            }
        }
    });

    // -------------------------------------------------------------------------
    // Populate Tables Dynamically
    // -------------------------------------------------------------------------
    function renderTeamTable(data) {
        const tbody = document.getElementById('teamTableBody');
        tbody.innerHTML = '';
        data.forEach(t => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>#${t.rank}</strong></td>
                <td><strong>${t.name}</strong></td>
                <td><span class="badge">${t.tag}</span></td>
                <td>${t.region}</td>
                <td>${t.matches}</td>
                <td><strong class="text-green">${t.wins}</strong></td>
                <td><strong>${t.winRate}%</strong></td>
                <td><span class="tier-badge ${t.winRate >= 70 ? 'tier-s' : t.winRate >= 50 ? 'tier-a' : 'tier-b'}">${t.status}</span></td>
            `;
            tbody.appendChild(tr);
        });
        document.getElementById('teamCount').innerText = `${data.length} Teams`;
    }

    function renderPlayerTable(data) {
        const tbody = document.getElementById('playerTableBody');
        tbody.innerHTML = '';
        data.forEach(p => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${p.name}</strong></td>
                <td>${p.team}</td>
                <td><span class="badge">${p.role}</span></td>
                <td><strong class="text-cyan">${p.kda}</strong></td>
                <td>${p.dpm}</td>
                <td><strong class="text-gold">${p.mvps} MVPs</strong></td>
                <td><span class="tier-badge ${p.kda >= 2.5 ? 'tier-s' : 'tier-a'}">${p.tier}</span></td>
            `;
            tbody.appendChild(tr);
        });
        document.getElementById('playerCount').innerText = `${data.length} Players`;
    }

    renderTeamTable(teamsData);
    renderPlayerTable(playersData);

    // -------------------------------------------------------------------------
    // Interactive Filtering & Search
    // -------------------------------------------------------------------------
    const regionFilter = document.getElementById('regionFilter');
    const globalSearch = document.getElementById('globalSearch');

    function applyFilters() {
        const selectedRegion = regionFilter.value;
        const query = globalSearch.value.toLowerCase().trim();

        let filteredTeams = teamsData.filter(t => {
            const matchRegion = (selectedRegion === 'ALL' || t.region === selectedRegion);
            const matchQuery = !query || t.name.toLowerCase().includes(query) || t.tag.toLowerCase().includes(query);
            return matchRegion && matchQuery;
        });

        let filteredPlayers = playersData.filter(p => {
            const matchQuery = !query || p.name.toLowerCase().includes(query) || p.team.toLowerCase().includes(query) || p.role.toLowerCase().includes(query);
            return matchQuery;
        });

        renderTeamTable(filteredTeams);
        renderPlayerTable(filteredPlayers);
    }

    regionFilter.addEventListener('change', applyFilters);
    globalSearch.addEventListener('input', applyFilters);

    // -------------------------------------------------------------------------
    // SQL Tabs Switching
    // -------------------------------------------------------------------------
    const tabs = document.querySelectorAll('.sql-tab');
    const panes = document.querySelectorAll('.sql-pane');

    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            panes.forEach(p => p.classList.remove('active'));

            tab.classList.add('active');
            const targetPane = document.getElementById(tab.dataset.tab);
            if (targetPane) targetPane.classList.add('active');
        });
    });
});
