import re

with open("d:/python project/app/html_content.py", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update Navigation
nav_old = """        <nav>
            <div class="nav-link active" onclick="switchTab('projects-view', this)">🏗️ Projects</div>"""
nav_new = """        <nav>
            <div class="nav-link active" onclick="switchTab('overview-view', this)">📈 Overview</div>
            <div class="nav-link" onclick="switchTab('projects-view', this)">🏗️ Projects</div>"""
content = content.replace(nav_old, nav_new)

# 2. Add Overview Section and deactivate projects-view
proj_view_old = """    <main>
        <!-- PROJECTS VIEW -->
        <section id="projects-view" class="view-section active">"""
proj_view_new = """    <main>
        <!-- OVERVIEW VIEW -->
        <section id="overview-view" class="view-section active">
            <div class="page-header">
                <h2 class="page-title">Impact Dashboard (SDG 10)</h2>
            </div>
            <div class="grid" id="metricsGrid">
                <div class="card project-card"><div class="loader"></div></div>
            </div>
        </section>

        <!-- PROJECTS VIEW -->
        <section id="projects-view" class="view-section">"""
content = content.replace(proj_view_old, proj_view_new)

# 3. Update Budget Select
budget_form_old = """                        <div class="form-group">
                            <label>Project ID (Lookup below)</label>
                            <input type="text" class="form-control" id="b_project_id" required>
                        </div>"""
budget_form_new = """                        <div class="form-group">
                            <label>Project</label>
                            <select class="form-control" id="b_project_id" required>
                                <option value="">Select a project...</option>
                            </select>
                        </div>"""
content = content.replace(budget_form_old, budget_form_new)

# 4. Docs link
docs_link_old = """<a href="/docs" class="nav-link" style="margin-top:2rem">📚 API Docs</a>"""
docs_link_new = """<a href="/docs" target="_blank" class="nav-link" style="margin-top:2rem">📚 API Docs</a>"""
content = content.replace(docs_link_old, docs_link_new)

# 5. JavaScript Switch Tab
switch_tab_old = """            if (viewId === 'projects-view') fetchProjects();
            if (viewId === 'budgets-view') fetchBudgets();
        }"""
switch_tab_new = """            if (viewId === 'overview-view') fetchMetrics();
            if (viewId === 'projects-view') fetchProjects();
            if (viewId === 'budgets-view') fetchBudgets();
        }"""
content = content.replace(switch_tab_old, switch_tab_new)

# 6. JavaScript fetchMetrics & Log Spend
js_inject = """

        // ====== OVERVIEW ======
        async function fetchMetrics() {
            try {
                const res = await fetch('/api/v1/dashboard/metrics');
                const data = await res.json();
                const m = data.sdg_10_indicators;
                const grid = document.getElementById('metricsGrid');
                grid.innerHTML = `
                    <div class="card" style="border-top: 4px solid var(--primary)">
                        <span style="color:var(--text-muted); font-size:0.9rem">Projects Completed</span>
                        <h2 style="font-size:2rem; margin-top:0.5rem">${m.projects_completed}</h2>
                    </div>
                    <div class="card" style="border-top: 4px solid var(--secondary)">
                        <span style="color:var(--text-muted); font-size:0.9rem">Communities Impacted</span>
                        <h2 style="font-size:2rem; margin-top:0.5rem">${m.communities_impacted}</h2>
                    </div>
                    <div class="card" style="border-top: 4px solid var(--accent)">
                        <span style="color:var(--text-muted); font-size:0.9rem">Funds Disbursed ($)</span>
                        <h2 style="font-size:2rem; margin-top:0.5rem">$${m.funds_disbursed.toLocaleString()}</h2>
                    </div>
                    <div class="card" style="border-top: 4px solid #f59e0b">
                        <span style="color:var(--text-muted); font-size:0.9rem">Est. Population Reached</span>
                        <h2 style="font-size:2rem; margin-top:0.5rem">${m.vulnerable_population_reached.toLocaleString()}</h2>
                    </div>
                `;
            } catch (err) { console.error('Failed to load metrics'); }
        }

        async function logSpend(budgetId) {
            const amount = prompt("Enter amount spent ($):");
            if (!amount || isNaN(amount) || amount <= 0) return;
            try {
                const res = await fetch(`/api/v1/budget/${budgetId}`, {
                    method: 'PUT',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({ amount_spent: parseFloat(amount) })
                });
                if (res.ok) {
                    fetchBudgets();
                } else {
                    alert("Failed to update spend.");
                }
            } catch(e) { alert("Error connecting to server."); }
        }
"""
fetch_func_start = """        // ====== PROJECTS ======"""
content = content.replace(fetch_func_start, js_inject + "\n" + fetch_func_start)


# 7. JavaScript projects update select dropdown
proj_inject_old = """                data.forEach(p => {
                    grid.innerHTML += `
                        <div class="card project-card">"""
proj_inject_new = """                const select = document.getElementById('b_project_id');
                select.innerHTML = '<option value="">Select a project...</option>';
                data.forEach(p => {
                    select.innerHTML += `<option value="${p._id}">${p.name} (${p.location})</option>`;
                    grid.innerHTML += `
                        <div class="card project-card">"""
content = content.replace(proj_inject_old, proj_inject_new)

# 8. Add spend button to budget cards
budget_card_old = """                            <div class="progress-container">
                                <div class="progress-bar" style="width: ${Math.min(pct, 100)}%"></div>
                            </div>
                        </div>"""
budget_card_new = """                            <div class="progress-container">
                                <div class="progress-bar" style="width: ${Math.min(pct, 100)}%"></div>
                            </div>
                            <button class="btn" style="margin-top: 1rem; padding: 0.5rem 1rem; font-size: 0.8rem; background: rgba(255,255,255,0.1); border: 1px solid var(--border);" onclick="logSpend('${b._id}')">Log Spend</button>
                        </div>"""
content = content.replace(budget_card_old, budget_card_new)

# 9. Initial load update
init_load_old = """        // Initial fetch
        window.addEventListener('DOMContentLoaded', fetchProjects);"""
init_load_new = """        // Initial fetch
        window.addEventListener('DOMContentLoaded', () => { fetchMetrics(); fetchProjects(); });"""
content = content.replace(init_load_old, init_load_new)


with open("d:/python project/app/html_content.py", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated successfully")
