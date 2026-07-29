/**
 * Minimalist Monochromatic E-sports Analytics Engine (app.js)
 * Connects directly to Flask Backend API (/api/kpis, /api/teams, /api/players, /api/tournaments, /api/sql/execute)
 */

document.addEventListener('DOMContentLoaded', () => {
    // -------------------------------------------------------------------------
    // Navigation Tabs Logic
    // -------------------------------------------------------------------------
    const navItems = document.querySelectorAll('.nav-item');
    const tabPanes = document.querySelectorAll('.tab-pane');
    const pageTitle = document.getElementById('pageTitle');

    const titles = {
        'tab-overview': 'Overview & Executive KPIs',
        'tab-registration': 'Registration Hub (Teams, Players & Tournaments)',
        'tab-matches': 'Match Performance Logging & Operations',
        'tab-analytics': 'Analytics & SQL Leaderboards',
        'tab-sql-lab': 'Live SQL Query Workbench',
        'tab-schema': '3NF Relational Database Schema & Documentation'
    };

    navItems.forEach(item => {
        item.addEventListener('click', () => {
            navItems.forEach(n => n.classList.remove('active'));
            tabPanes.forEach(p => p.classList.remove('active'));

            item.classList.add('active');
            const targetTab = item.dataset.tab;
            const targetPane = document.getElementById(targetTab);
            if (targetPane) targetPane.classList.add('active');

            if (pageTitle && titles[targetTab]) {
                pageTitle.innerText = titles[targetTab];
            }
        });
    });

    // -------------------------------------------------------------------------
    // Toggle SQL Queries Drawer
    // -------------------------------------------------------------------------
    const toggleSqlBtn = document.getElementById('toggleSqlBtn');
    let showSql = false;

    toggleSqlBtn.addEventListener('click', () => {
        showSql = !showSql;
        const drawers = document.querySelectorAll('.sql-drawer');
        drawers.forEach(d => {
            if (showSql) d.classList.remove('hidden');
            else d.classList.add('hidden');
        });
        toggleSqlBtn.innerHTML = showSql 
            ? '<i class="fa-solid fa-code-compare"></i> Hide SQL Queries' 
            : '<i class="fa-solid fa-code"></i> Toggle SQL Queries';
    });

    // -------------------------------------------------------------------------
    // Load Overview & KPIs
    // -------------------------------------------------------------------------
    async function loadOverviewData() {
        try {
            const res = await fetch('/api/kpis');
            if (!res.ok) return;
            const data = await res.json();

            document.getElementById('kpiPrize').innerText = data.total_prize_pool;
            document.getElementById('kpiTopTeam').innerText = data.top_team;
            document.getElementById('kpiKda').innerText = `${data.league_avg_kda} KDA`;
            document.getElementById('kpiMvp').innerText = data.league_mvp;
        } catch (e) {
            console.error('KPI Load Error:', e);
        }
    }

    // -------------------------------------------------------------------------
    // Load Teams Data
    // -------------------------------------------------------------------------
    async function loadTeamsData() {
        try {
            const res = await fetch('/api/teams');
            if (!res.ok) return;
            const result = await res.json();
            renderTeamLeaderboard(result.data);
            renderTeamChart(result.data);
            populateTeamSelects(result.data);
        } catch (e) {
            console.error('Teams Load Error:', e);
        }
    }

    function renderTeamLeaderboard(teams) {
        const tbody = document.getElementById('teamLeaderboardBody');
        if (!tbody) return;
        tbody.innerHTML = '';

        teams.forEach(t => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>#${t.rank}</strong></td>
                <td><strong>${t.team_name}</strong></td>
                <td>${t.region}</td>
                <td>${t.coach || 'N/A'}</td>
                <td>${t.matches_played}</td>
                <td><strong style="color: #ffffff">${t.wins}</strong></td>
                <td><strong>${t.win_rate_pct}%</strong></td>
            `;
            tbody.appendChild(tr);
        });
    }

    function populateTeamSelects(teams) {
        const regPlayerTeam = document.getElementById('regPlayerTeam');
        if (regPlayerTeam) {
            regPlayerTeam.innerHTML = '';
            teams.forEach(t => {
                const opt = document.createElement('option');
                opt.value = t.team_id;
                opt.innerText = t.team_name;
                regPlayerTeam.appendChild(opt);
            });
        }
    }

    // -------------------------------------------------------------------------
    // Load Players Data
    // -------------------------------------------------------------------------
    async function loadPlayersData() {
        try {
            const res = await fetch('/api/players');
            if (!res.ok) return;
            const result = await res.json();
            renderPlayerLeaderboard(result.data);
            populatePlayerSelects(result.data);
        } catch (e) {
            console.error('Players Load Error:', e);
        }
    }

    function renderPlayerLeaderboard(players) {
        const tbody = document.getElementById('playerLeaderboardBody');
        if (!tbody) return;
        tbody.innerHTML = '';

        players.forEach(p => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${p.nickname}</strong></td>
                <td>${p.team_name}</td>
                <td><code>${p.role}</code></td>
                <td>${p.total_kills}</td>
                <td><strong style="color: #ffffff">${p.kda_ratio}</strong></td>
                <td>${p.avg_damage} HP</td>
                <td>${p.avg_headshot || '40'}%</td>
            `;
            tbody.appendChild(tr);
        });
    }

    function populatePlayerSelects(players) {
        const logMatchPlayer = document.getElementById('logMatchPlayer');
        if (logMatchPlayer) {
            logMatchPlayer.innerHTML = '';
            players.forEach(p => {
                const opt = document.createElement('option');
                opt.value = p.player_id;
                opt.innerText = `${p.nickname} (${p.team_name})`;
                logMatchPlayer.appendChild(opt);
            });
        }
    }

    // -------------------------------------------------------------------------
    // Load Tournaments Data
    // -------------------------------------------------------------------------
    async function loadTournamentsData() {
        try {
            const res = await fetch('/api/tournaments');
            if (!res.ok) return;
            const tourneys = await res.json();
            renderTournamentsTable(tourneys);
            populateTourneySelects(tourneys);
        } catch (e) {
            console.error('Tournaments Load Error:', e);
        }
    }

    function renderTournamentsTable(tourneys) {
        const tbody = document.getElementById('tourneyTableBody');
        if (!tbody) return;
        tbody.innerHTML = '';

        tourneys.forEach(tr_item => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><code>#${tr_item.Tournament_ID}</code></td>
                <td><strong>${tr_item.Tournament_Name}</strong></td>
                <td><code>${tr_item.Game_Title}</code></td>
                <td>${tr_item.Start_Date}</td>
                <td><strong>$${parseFloat(tr_item.Prize_Pool).toLocaleString('en-US', {minimumFractionDigits: 2})}</strong></td>
            `;
            tbody.appendChild(tr);
        });
    }

    function populateTourneySelects(tourneys) {
        const logMatchTourney = document.getElementById('logMatchTourney');
        if (logMatchTourney) {
            logMatchTourney.innerHTML = '';
            tourneys.forEach(t => {
                const opt = document.createElement('option');
                opt.value = t.Tournament_ID;
                opt.innerText = t.Tournament_Name;
                logMatchTourney.appendChild(opt);
            });
        }
    }

    // -------------------------------------------------------------------------
    // Load Match Performance Logs
    // -------------------------------------------------------------------------
    async function loadMatchLogs() {
        try {
            const res = await fetch('/api/matches');
            if (!res.ok) return;
            const matches = await res.json();
            renderMatchLogsTable(matches);
        } catch (e) {
            console.error('Match Logs Error:', e);
        }
    }

    function renderMatchLogsTable(matches) {
        const tbody = document.getElementById('matchLogsBody');
        if (!tbody) return;
        tbody.innerHTML = '';

        matches.forEach(m => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><code>#${m.Match_ID}</code></td>
                <td>${m.Tournament_Name}</td>
                <td><strong>${m.Player_Name}</strong></td>
                <td>${m.Kills}/${m.Deaths}/${m.Assists}</td>
                <td>${m.Damage_Dealt} HP</td>
                <td>${m.Headshot_Percentage}%</td>
                <td><strong>${m.Match_Result}</strong></td>
                <td><button class="btn-secondary btn-del" data-id="${m.Match_ID}">Delete</button></td>
            `;
            tbody.appendChild(tr);
        });

        // Add Delete Button Listeners
        document.querySelectorAll('.btn-del').forEach(btn => {
            btn.addEventListener('click', async () => {
                const matchId = btn.dataset.id;
                if (confirm(`Delete match record #${matchId}?`)) {
                    await fetch(`/api/matches/${matchId}`, { method: 'DELETE' });
                    loadMatchLogs();
                    loadOverviewData();
                }
            });
        });
    }

    // -------------------------------------------------------------------------
    // Form Submission Handlers
    // -------------------------------------------------------------------------

    // Add Team
    const addTeamForm = document.getElementById('addTeamForm');
    if (addTeamForm) {
        addTeamForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const payload = {
                team_name: document.getElementById('regTeamName').value,
                region: document.getElementById('regTeamRegion').value,
                coach: document.getElementById('regTeamCoach').value
            };

            const res = await fetch('/api/teams', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            if (res.ok) {
                alert('Team registered successfully!');
                addTeamForm.reset();
                loadTeamsData();
            }
        });
    }

    // Add Player
    const addPlayerForm = document.getElementById('addPlayerForm');
    if (addPlayerForm) {
        addPlayerForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const payload = {
                player_name: document.getElementById('regPlayerName').value,
                team_id: document.getElementById('regPlayerTeam').value,
                role: document.getElementById('regPlayerRole').value,
                age: document.getElementById('regPlayerAge').value,
                total_earnings: document.getElementById('regPlayerEarn').value
            };

            const res = await fetch('/api/players', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            if (res.ok) {
                alert('Player registered successfully!');
                addPlayerForm.reset();
                loadPlayersData();
            }
        });
    }

    // Add Tournament
    const addTourneyForm = document.getElementById('addTourneyForm');
    if (addTourneyForm) {
        addTourneyForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const payload = {
                tournament_name: document.getElementById('regTourneyName').value,
                game_title: document.getElementById('regTourneyGame').value,
                start_date: document.getElementById('regTourneyDate').value,
                prize_pool: document.getElementById('regTourneyPrize').value
            };

            const res = await fetch('/api/tournaments', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            if (res.ok) {
                alert('Tournament created successfully!');
                addTourneyForm.reset();
                loadTournamentsData();
                loadOverviewData();
            }
        });
    }

    // Log Match
    const logMatchForm = document.getElementById('logMatchForm');
    if (logMatchForm) {
        logMatchForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const payload = {
                tournament_id: document.getElementById('logMatchTourney').value,
                player_id: document.getElementById('logMatchPlayer').value,
                kills: document.getElementById('logKills').value,
                deaths: document.getElementById('logDeaths').value,
                assists: document.getElementById('logAssists').value,
                damage_dealt: document.getElementById('logDamage').value,
                headshot_percentage: document.getElementById('logHeadshot').value,
                match_result: document.getElementById('logResult').value
            };

            const res = await fetch('/api/matches', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            if (res.ok) {
                alert('Match performance logged successfully!');
                logMatchForm.reset();
                loadMatchLogs();
                loadOverviewData();
            }
        });
    }

    // -------------------------------------------------------------------------
    // Live SQL Query Console Logic
    // -------------------------------------------------------------------------
    const runSqlBtn = document.getElementById('runSqlBtn');
    const sqlInput = document.getElementById('sqlQueryInput');
    const queryStatus = document.getElementById('queryStatus');

    async function executeSqlQuery(query) {
        queryStatus.innerText = 'Executing query on database...';
        queryStatus.style.color = '#a1a1aa';

        try {
            const res = await fetch('/api/sql/execute', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query: query })
            });

            const result = await res.json();

            if (!res.ok) {
                queryStatus.innerText = `Error: ${result.error}`;
                queryStatus.style.color = '#ef4444';
                return;
            }

            queryStatus.innerText = `Query executed successfully (${result.row_count} rows returned)`;
            queryStatus.style.color = '#ffffff';

            renderSqlTable(result.columns, result.rows);
        } catch (err) {
            queryStatus.innerText = `Execution failed: ${err.message}`;
            queryStatus.style.color = '#ef4444';
        }
    }

    function renderSqlTable(columns, rows) {
        const thead = document.getElementById('sqlOutputHead');
        const tbody = document.getElementById('sqlOutputBody');

        thead.innerHTML = '';
        tbody.innerHTML = '';

        if (!columns || columns.length === 0) return;

        const trHead = document.createElement('tr');
        columns.forEach(col => {
            const th = document.createElement('th');
            th.innerText = col;
            trHead.appendChild(th);
        });
        thead.appendChild(trHead);

        rows.forEach(r => {
            const tr = document.createElement('tr');
            r.forEach(val => {
                const td = document.createElement('td');
                td.innerText = val;
                tr.appendChild(td);
            });
            tbody.appendChild(tr);
        });
    }

    if (runSqlBtn) {
        runSqlBtn.addEventListener('click', () => {
            const query = sqlInput.value.trim();
            if (query) executeSqlQuery(query);
        });
    }

    document.querySelectorAll('.btn-preset').forEach(btn => {
        btn.addEventListener('click', () => {
            const query = btn.dataset.query;
            sqlInput.value = query;
            executeSqlQuery(query);
        });
    });

    // -------------------------------------------------------------------------
    // Monochromatic Chart Rendering
    // -------------------------------------------------------------------------
    let teamChartInstance = null;
    let trendChartInstance = null;

    function renderTeamChart(teams) {
        const canvas = document.getElementById('teamChart');
        if (!canvas) return;
        const ctx = canvas.getContext('2d');
        if (teamChartInstance) teamChartInstance.destroy();

        teamChartInstance = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: teams.slice(0, 8).map(t => t.team_name),
                datasets: [{
                    label: 'Wins',
                    data: teams.slice(0, 8).map(t => t.wins),
                    backgroundColor: '#ffffff'
                }, {
                    label: 'Win Rate %',
                    data: teams.slice(0, 8).map(t => t.win_rate_pct),
                    backgroundColor: '#52525b'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { labels: { color: '#a1a1aa' } } },
                scales: {
                    x: { ticks: { color: '#a1a1aa' }, grid: { color: '#27272a' } },
                    y: { ticks: { color: '#a1a1aa' }, grid: { color: '#27272a' } }
                }
            }
        });
    }

    function renderTrendChart() {
        const canvas = document.getElementById('trendChart');
        if (!canvas) return;
        const ctx = canvas.getContext('2d');
        if (trendChartInstance) trendChartInstance.destroy();

        trendChartInstance = new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['Jan 2025', 'Feb 2025', 'Mar 2025', 'Apr 2025', 'May 2025'],
                datasets: [{
                    label: 'Matches Played',
                    data: [5, 9, 7, 9, 4],
                    borderColor: '#ffffff',
                    backgroundColor: 'rgba(255, 255, 255, 0.1)',
                    fill: true,
                    tension: 0.2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { labels: { color: '#a1a1aa' } } },
                scales: {
                    x: { ticks: { color: '#a1a1aa' }, grid: { color: '#27272a' } },
                    y: { ticks: { color: '#a1a1aa' }, grid: { color: '#27272a' } }
                }
            }
        });
    }

    // Initial Data Loads
    loadOverviewData();
    loadTeamsData();
    loadPlayersData();
    loadTournamentsData();
    loadMatchLogs();
    renderTrendChart();
});
