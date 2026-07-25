import json

def build():
    with open("data.js", "r", encoding="utf-8") as f:
        data_str = f.read()

    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Abhi's DSA Tracker</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=JetBrains+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/atom-one-dark.min.css">
<style>
:root {
    --bg-app: #F0F4FF;
    --card-surface: #FFFFFF;
    --primary-accent: #6C63FF;
    --secondary-accent: #FF7043;
    --success-green: #43A047;
    --soft-teal: #26C6DA;
    --text-primary: #1A1A2E;
    --text-secondary: #6B7280;
    --border-color: #E2E8F0;
    --solved-bg: #F0FFF4;
    --code-bg: #1E1E2E;
    --code-text: #CDD6F4;
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    font-family: 'Inter', sans-serif;
}

body {
    background-color: var(--bg-app);
    color: var(--text-primary);
    line-height: 1.5;
}

/* Header Banner */
.hero-banner {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 12px 40px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    position: sticky;
    top: 0;
    z-index: 100;
}

.hero-content {
    max-width: 1400px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 16px;
}

.hero-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.hero-top h1 {
    font-weight: 700;
    letter-spacing: -0.5px;
    font-size: 1.5rem;
}

.reset-btn {
    background: rgba(255, 255, 255, 0.2);
    border: 1px solid rgba(255, 255, 255, 0.4);
    color: white;
    padding: 8px 16px;
    border-radius: 8px;
    cursor: pointer;
    font-weight: 600;
    transition: all 0.2s;
    display: flex;
    align-items: center;
    gap: 8px;
}

.reset-btn:hover {
    background: rgba(255, 255, 255, 0.3);
}

.progress-section {
    display: flex;
    align-items: center;
    gap: 16px;
}

.progress-text {
    font-weight: 600;
    min-width: 150px;
}

.progress-bar-container {
    flex-grow: 1;
    background: rgba(255,255,255,0.2);
    height: 12px;
    border-radius: 6px;
    overflow: hidden;
    position: relative;
}

.progress-bar-fill {
    background: var(--success-green);
    height: 100%;
    width: 0%;
    transition: width 0.5s ease;
}

.progress-stats {
    font-size: 0.9rem;
    opacity: 0.9;
    display: flex;
    gap: 24px;
}

/* Layout */
.main-container {
    max-width: 1400px;
    margin: 32px auto;
    display: flex;
    align-items: flex-start;
    gap: 32px;
    padding: 0 20px;
}

/* Sidebar */
.sidebar {
    width: 260px;
    flex-shrink: 0;
    display: flex;
    flex-direction: column;
    gap: 20px;
    position: sticky;
    top: 90px;
    max-height: calc(100vh - 110px);
    overflow-y: auto;
    padding-right: 8px;
}

.sidebar::-webkit-scrollbar { width: 6px; }
.sidebar::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 3px; }

.filter-group {
    background: var(--card-surface);
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    border: 1px solid var(--border-color);
}

.filter-group h3 {
    font-size: 1rem;
    font-weight: 600;
    margin-bottom: 12px;
    color: var(--text-primary);
}

.filter-option {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
    font-size: 0.9rem;
    color: var(--text-secondary);
    cursor: pointer;
}

.filter-option input {
    cursor: pointer;
}

.topic-progress-item {
    margin-bottom: 12px;
}

.topic-progress-header {
    display: flex;
    justify-content: space-between;
    font-size: 0.85rem;
    color: var(--text-secondary);
    margin-bottom: 4px;
}

.topic-progress-bar {
    height: 6px;
    background: var(--border-color);
    border-radius: 3px;
    overflow: hidden;
}

.topic-progress-fill {
    height: 100%;
    background: var(--primary-accent);
    transition: width 0.3s;
}

/* Main Content */
.content-area {
    flex-grow: 1;
    min-width: 0;
}

.search-bar {
    width: 100%;
    padding: 16px 20px;
    border-radius: 12px;
    border: 1px solid var(--border-color);
    background: var(--card-surface);
    font-size: 1rem;
    margin-bottom: 12px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    outline: none;
}

.search-bar:focus {
    border-color: var(--primary-accent);
}

.search-results-info {
    font-size: 0.9rem;
    color: var(--text-secondary);
    margin-bottom: 24px;
}

/* Card Grid */
.cards-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 20px;
}

.problem-card {
    background: var(--card-surface);
    border-radius: 12px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    padding: 20px;
    border: 1px solid var(--border-color);
    transition: transform 0.2s, box-shadow 0.2s;
    display: flex;
    flex-direction: column;
    gap: 16px;
    position: relative;
}

.problem-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}

.problem-card.has-code {
    border-left: 4px solid var(--primary-accent);
}

.problem-card.no-code {
    border-left: 4px dashed var(--border-color);
}

.problem-card.solved {
    background: var(--solved-bg);
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
}

.card-title-group {
    display: flex;
    align-items: center;
    gap: 12px;
}

.solve-checkbox {
    width: 20px;
    height: 20px;
    cursor: pointer;
    accent-color: var(--success-green);
}

.card-id {
    font-size: 0.85rem;
    color: var(--text-secondary);
    font-family: 'JetBrains Mono', monospace;
}

.sheet-badge {
    font-size: 0.75rem;
    padding: 4px 8px;
    background: #EDF2F7;
    color: #4A5568;
    border-radius: 4px;
    font-weight: 600;
}

.problem-title {
    font-size: 1rem;
    font-weight: 600;
    line-height: 1.4;
}

.card-tags {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}

.tag {
    font-size: 0.8rem;
    padding: 4px 12px;
    border-radius: 16px;
    font-weight: 500;
}

/* Tag Colors */
.tag.easy { background: #E8F5E9; color: #2E7D32; }
.tag.medium { background: #FFF3E0; color: #E65100; }
.tag.hard { background: #FFEBEE; color: #C62828; }

.topic-Basic-Programs { background: #FFF3E0; color: #F57C00; }
.topic-Arrays { background: #E3F2FD; color: #1565C0; }
.topic-Strings { background: #E8F5E9; color: #2E7D32; }
.topic-Sorting { background: #F3E5F5; color: #6A1B9A; }
.topic-Stack---Queue { background: #FFEBEE; color: #C62828; }
.topic-Binary-Search { background: #E0F7FA; color: #00838F; }
.topic-Linked-List { background: #FFF8E1; color: #F57F17; }
.topic-Recursion { background: #FCE4EC; color: #AD1457; }
.topic-Patterns { background: #ECEFF1; color: #455A64; }
.topic-Numbers { background: #F5F5F5; color: #616161; }
.topic-Trees { background: #F1F8E9; color: #33691E; }
.topic-Dynamic-Programming { background: #EFEBE9; color: #4E342E; }
.topic-Bit-Manipulation { background: #E0F2F1; color: #00695C; }
.topic-Math { background: #FBE9E7; color: #D84315; }

.card-actions {
    display: flex;
    gap: 12px;
    margin-top: auto;
}

.action-btn {
    background: none;
    border: 1px solid var(--border-color);
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--text-primary);
    cursor: pointer;
    transition: background 0.2s;
    display: flex;
    align-items: center;
    gap: 6px;
    text-decoration: none;
}

.action-btn:hover {
    background: #F7FAFC;
}

.action-btn.primary {
    background: var(--primary-accent);
    color: white;
    border-color: var(--primary-accent);
}

.action-btn.primary:hover {
    background: #5a52d5;
}

.expandable-panel {
    max-height: 0;
    overflow: hidden;
    transition: max-height 0.3s ease, opacity 0.3s ease, margin 0.3s ease;
    opacity: 0;
    margin-top: 0;
}

.expandable-panel.open {
    max-height: 800px;
    opacity: 1;
    margin-top: 16px;
    overflow-y: auto;
}

.code-block-container {
    background: var(--code-bg);
    border-radius: 8px;
    position: relative;
}

.code-block-container pre {
    margin: 0;
    padding: 16px;
}

.code-block-container code {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    color: var(--code-text);
}

.copy-btn {
    position: absolute;
    top: 8px;
    right: 8px;
    background: rgba(255,255,255,0.1);
    color: white;
    border: none;
    padding: 4px 8px;
    border-radius: 4px;
    font-size: 0.75rem;
    cursor: pointer;
}

.copy-btn:hover {
    background: rgba(255,255,255,0.2);
}

.examples-panel {
    background: #F7FAFC;
    padding: 16px;
    border-radius: 8px;
    border: 1px solid var(--border-color);
    font-size: 0.85rem;
}

.example-row {
    margin-bottom: 8px;
}

.example-label {
    font-weight: 600;
    color: var(--text-secondary);
}

.example-value {
    font-family: 'JetBrains Mono', monospace;
    background: white;
    padding: 2px 6px;
    border-radius: 4px;
    border: 1px solid #EDF2F7;
    margin-left: 8px;
}

.explanation {
    margin-top: 12px;
    font-style: italic;
    color: var(--text-secondary);
}

.code-input-area {
    width: 100%;
    min-height: 150px;
    background: var(--code-bg);
    color: var(--code-text);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    padding: 16px;
    border-radius: 8px;
    border: none;
    resize: vertical;
    outline: none;
    margin-bottom: 8px;
}

.code-input-area:focus {
    box-shadow: 0 0 0 2px var(--primary-accent);
}

/* Responsive */
@media (max-width: 1024px) {
    .main-container {
        flex-direction: column;
    }
    .sidebar {
        width: 100%;
        position: static;
        max-height: none;
        overflow-y: visible;
        padding-right: 0;
    }
    .cards-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 768px) {
    .cards-grid {
        grid-template-columns: 1fr;
    }
    .hero-top {
        flex-direction: column;
        align-items: flex-start;
        gap: 12px;
    }
    .progress-section {
        flex-direction: column;
        align-items: flex-start;
    }
}

</style>
</head>
<body>

<div class="hero-banner">
    <div class="hero-content">
        <div class="hero-top">
            <h1>Abhi's DSA Tracker</h1>
            <button class="reset-btn" onclick="resetProgress()">🔄 Reset Progress</button>
        </div>
        
        <div class="progress-section">
            <div class="progress-text" id="total-solved-text">Total Solved: 0 / 0</div>
            <div class="progress-bar-container">
                <div class="progress-bar-fill" id="total-progress-bar"></div>
            </div>
            <div class="progress-text" id="total-percentage">0%</div>
        </div>
        
        <div class="progress-stats">
            <span id="tcs-stats">TCS NQT: 0 / 0</span>
            <span id="dsa-stats">DSA Sheet: 0 / 0</span>
        </div>
    </div>
</div>

<div class="main-container">
    <div class="sidebar">
        <div class="filter-group">
            <h3>Sheet Filter</h3>
            <label class="filter-option"><input type="radio" name="sheet" value="All" checked> All Problems</label>
            <label class="filter-option"><input type="radio" name="sheet" value="TCS NQT"> TCS NQT Only</label>
            <label class="filter-option"><input type="radio" name="sheet" value="DSA Sheet"> DSA Sheet Only</label>
        </div>

        <div class="filter-group">
            <h3>Status</h3>
            <label class="filter-option"><input type="radio" name="status" value="All" checked> All</label>
            <label class="filter-option"><input type="radio" name="status" value="Solved"> Solved</label>
            <label class="filter-option"><input type="radio" name="status" value="Unsolved"> Not Solved</label>
            <label class="filter-option"><input type="radio" name="status" value="HasCode"> Has Code</label>
            <label class="filter-option"><input type="radio" name="status" value="NoCode"> No Code Yet</label>
        </div>
        
        <div class="filter-group">
            <h3>Difficulty</h3>
            <label class="filter-option"><input type="radio" name="difficulty" value="All" checked> All</label>
            <label class="filter-option"><input type="radio" name="difficulty" value="Easy"> Easy</label>
            <label class="filter-option"><input type="radio" name="difficulty" value="Medium"> Medium</label>
            <label class="filter-option"><input type="radio" name="difficulty" value="Hard"> Hard</label>
        </div>

        <div class="filter-group" id="topic-filters-container">
            <h3>Topics</h3>
            <!-- Topics injected here -->
        </div>
        
        <div class="filter-group" id="topic-progress-container">
            <h3>Topic Progress</h3>
            <!-- Topic progress injected here -->
        </div>
    </div>

    <div class="content-area">
        <input type="text" class="search-bar" id="search-input" placeholder="Search problems by title...">
        <div class="search-results-info" id="results-count">Loading results...</div>
        
        <div class="cards-grid" id="cards-container">
            <!-- Cards injected here -->
        </div>
    </div>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
<script>
// INSERT_DATA_HERE

// User Progress Schema in localStorage:
// abhi_dsa_progress = { "tcs_001": { solved: true, userCode: "class Main..." } }

let progressData = {};

function loadProgress() {
    try {
        const stored = localStorage.getItem('abhi_dsa_progress');
        if (stored) progressData = JSON.parse(stored);
    } catch(e) {
        console.error("Failed to load progress", e);
    }
}

function saveProgress() {
    localStorage.setItem('abhi_dsa_progress', JSON.stringify(progressData));
    updateStats();
}

function resetProgress() {
    if (confirm("Reset your solved progress? Your code will NOT be deleted. Only your solved/unsolved checkmarks will go back to zero.")) {
        for (let id in progressData) {
            progressData[id].solved = false;
        }
        saveProgress();
        renderCards();
    }
}

function getProblemTopicClass(topic) {
    let clean = topic.replace(/[^a-zA-Z0-9]/g, '-');
    return 'topic-' + clean;
}

// Current Filter State
let currentFilters = {
    search: "",
    sheet: "All",
    status: "All",
    difficulty: "All",
    topics: new Set()
};

function initFilters() {
    const topics = [...new Set(PROBLEMS.map(p => p.topic))];
    const tContainer = document.getElementById('topic-filters-container');
    
    // Check All Topics
    const allLabel = document.createElement('label');
    allLabel.className = 'filter-option';
    allLabel.innerHTML = `<input type="checkbox" id="topic-all" checked> All Topics`;
    allLabel.querySelector('input').addEventListener('change', (e) => {
        if(e.target.checked) {
            currentFilters.topics.clear();
            document.querySelectorAll('.topic-cb').forEach(cb => cb.checked = false);
            renderCards();
        }
    });
    tContainer.appendChild(allLabel);
    
    topics.forEach(topic => {
        const lbl = document.createElement('label');
        lbl.className = 'filter-option';
        lbl.innerHTML = `<input type="checkbox" class="topic-cb" value="${topic}"> ${topic}`;
        lbl.querySelector('input').addEventListener('change', (e) => {
            document.getElementById('topic-all').checked = false;
            if(e.target.checked) currentFilters.topics.add(topic);
            else currentFilters.topics.delete(topic);
            if(currentFilters.topics.size === 0) document.getElementById('topic-all').checked = true;
            renderCards();
        });
        tContainer.appendChild(lbl);
    });

    document.querySelectorAll('input[name="sheet"]').forEach(r => {
        r.addEventListener('change', e => { currentFilters.sheet = e.target.value; renderCards(); });
    });
    document.querySelectorAll('input[name="status"]').forEach(r => {
        r.addEventListener('change', e => { currentFilters.status = e.target.value; renderCards(); });
    });
    document.querySelectorAll('input[name="difficulty"]').forEach(r => {
        r.addEventListener('change', e => { currentFilters.difficulty = e.target.value; renderCards(); });
    });
    
    let debounceTimer;
    document.getElementById('search-input').addEventListener('input', e => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
            currentFilters.search = e.target.value.toLowerCase();
            renderCards();
        }, 200);
    });
}

function updateStats() {
    let totalSolved = 0;
    let tcsSolved = 0;
    let dsaSolved = 0;
    let tcsTotal = 0;
    let dsaTotal = 0;
    
    let topicStats = {};

    PROBLEMS.forEach(p => {
        let isSolved = progressData[p.id] && progressData[p.id].solved;
        
        if (p.sheet === "TCS NQT") {
            tcsTotal++;
            if(isSolved) tcsSolved++;
        } else {
            dsaTotal++;
            if(isSolved) dsaSolved++;
        }
        
        if(isSolved) totalSolved++;
        
        if (!topicStats[p.topic]) topicStats[p.topic] = { total: 0, solved: 0 };
        topicStats[p.topic].total++;
        if(isSolved) topicStats[p.topic].solved++;
    });

    let total = tcsTotal + dsaTotal;
    let pct = total === 0 ? 0 : Math.round((totalSolved / total) * 100);

    document.getElementById('total-solved-text').innerText = `Total Solved: ${totalSolved} / ${total}`;
    document.getElementById('total-percentage').innerText = `${pct}%`;
    document.getElementById('total-progress-bar').style.width = `${pct}%`;
    
    document.getElementById('tcs-stats').innerText = `TCS NQT: ${tcsSolved} / ${tcsTotal}`;
    document.getElementById('dsa-stats').innerText = `DSA Sheet: ${dsaSolved} / ${dsaTotal}`;
    
    // Update Topic Progress sidebar
    const tpContainer = document.getElementById('topic-progress-container');
    tpContainer.innerHTML = '<h3>Topic Progress</h3>';
    for (let t in topicStats) {
        let ts = topicStats[t];
        let tpct = Math.round((ts.solved / ts.total) * 100);
        tpContainer.innerHTML += `
            <div class="topic-progress-item">
                <div class="topic-progress-header">
                    <span>${t}</span>
                    <span>${ts.solved} / ${ts.total}</span>
                </div>
                <div class="topic-progress-bar">
                    <div class="topic-progress-fill" style="width: ${tpct}%"></div>
                </div>
            </div>
        `;
    }
}

function toggleSolved(id) {
    if (!progressData[id]) progressData[id] = { solved: false, userCode: null };
    progressData[id].solved = !progressData[id].solved;
    saveProgress();
    
    const card = document.getElementById(`card-${id}`);
    const cb = document.getElementById(`cb-${id}`);
    cb.checked = progressData[id].solved;
    if (progressData[id].solved) {
        card.classList.add('solved');
    } else {
        card.classList.remove('solved');
    }
}

function togglePanel(id, panelType) {
    const codePanel = document.getElementById(`code-panel-${id}`);
    const examplesPanel = document.getElementById(`examples-panel-${id}`);
    
    if (panelType === 'code') {
        if (codePanel) codePanel.classList.toggle('open');
        if (examplesPanel) examplesPanel.classList.remove('open');
    } else {
        if (examplesPanel) examplesPanel.classList.toggle('open');
        if (codePanel) codePanel.classList.remove('open');
    }
}

function saveUserCode(id) {
    const ta = document.getElementById(`textarea-${id}`);
    const val = ta.value.trim();
    if (!val) return;
    
    if (!progressData[id]) progressData[id] = { solved: false, userCode: null };
    progressData[id].userCode = val;
    saveProgress();
    
    // re-render to change to read-only
    renderCards();
}

function copyCode(id) {
    const block = document.getElementById(`code-content-${id}`);
    if(block) {
        navigator.clipboard.writeText(block.innerText).then(() => {
            alert('Code copied!');
        });
    }
}

function renderCards() {
    const container = document.getElementById('cards-container');
    container.innerHTML = '';
    
    let count = 0;

    PROBLEMS.forEach(p => {
        let pData = progressData[p.id] || { solved: false, userCode: null };
        let hasCode = (p.code !== null && p.code.trim() !== '') || (pData.userCode !== null);
        let actualCode = pData.userCode !== null ? pData.userCode : p.code;
        
        // Apply Filters
        if (currentFilters.search && !p.title.toLowerCase().includes(currentFilters.search)) return;
        if (currentFilters.sheet !== "All" && p.sheet !== currentFilters.sheet) return;
        
        if (currentFilters.status === "Solved" && !pData.solved) return;
        if (currentFilters.status === "Unsolved" && pData.solved) return;
        if (currentFilters.status === "HasCode" && !hasCode) return;
        if (currentFilters.status === "NoCode" && hasCode) return;
        
        if (currentFilters.difficulty !== "All" && p.difficulty !== currentFilters.difficulty) return;
        
        if (currentFilters.topics.size > 0 && !currentFilters.topics.has(p.topic)) return;
        
        count++;

        const card = document.createElement('div');
        card.className = `problem-card ${hasCode ? 'has-code' : 'no-code'} ${pData.solved ? 'solved' : ''}`;
        card.id = `card-${p.id}`;

        let tryUrl = p.sheet === "TCS NQT" ? "https://www.onlinegdb.com/online_java_compiler" : (p.leetcodeUrl || "https://leetcode.com/problemset/all/");

        let codeSectionHTML = '';
        if (hasCode) {
            codeSectionHTML = `
                <div class="expandable-panel" id="code-panel-${p.id}">
                    <div class="code-block-container">
                        <button class="copy-btn" onclick="copyCode('${p.id}')">Copy</button>
                        <pre><code class="language-java" id="code-content-${p.id}">${actualCode.replace(/</g, "&lt;").replace(/>/g, "&gt;")}</code></pre>
                    </div>
                </div>
            `;
        } else {
            codeSectionHTML = `
                <div class="expandable-panel" id="code-panel-${p.id}">
                    <textarea class="code-input-area" id="textarea-${p.id}" placeholder="Type your Java code here..."></textarea>
                    <button class="action-btn primary" onclick="saveUserCode('${p.id}')">Save Code</button>
                </div>
            `;
        }

        let examplesHTML = '';
        if (p.exampleInput || p.exampleOutput || p.explanation) {
            examplesHTML = `
                <div class="expandable-panel" id="examples-panel-${p.id}">
                    <div class="examples-panel">
                        ${p.exampleInput ? `<div class="example-row"><span class="example-label">Input:</span><span class="example-value">${p.exampleInput}</span></div>` : ''}
                        ${p.exampleOutput ? `<div class="example-row"><span class="example-label">Output:</span><span class="example-value">${p.exampleOutput}</span></div>` : ''}
                        ${p.explanation ? `<div class="explanation">${p.explanation}</div>` : ''}
                    </div>
                </div>
            `;
        }

        card.innerHTML = `
            <div class="card-header">
                <div class="card-title-group">
                    <input type="checkbox" class="solve-checkbox" id="cb-${p.id}" ${pData.solved ? 'checked' : ''} onchange="toggleSolved('${p.id}')">
                    <span class="card-id">#${p.id}</span>
                </div>
                <span class="sheet-badge">${p.sheet}</span>
            </div>
            
            <div class="problem-title">${p.title}</div>
            
            <div class="card-tags">
                <span class="tag ${getProblemTopicClass(p.topic)}">${p.topic}</span>
                <span class="tag ${p.difficulty.toLowerCase()}">${p.difficulty}</span>
            </div>
            
            <div class="card-actions">
                <button class="action-btn" onclick="togglePanel('${p.id}', 'code')">
                    ${hasCode ? '▶ View Code' : '✍️ Add Code'}
                </button>
                <button class="action-btn" onclick="togglePanel('${p.id}', 'examples')">📋 Examples</button>
                <a href="${tryUrl}" target="_blank" class="action-btn">🔗 Try on ${p.sheet === 'TCS NQT' ? 'GFG/GDB' : 'LeetCode'}</a>
            </div>
            
            ${codeSectionHTML}
            ${examplesHTML}
        `;

        container.appendChild(card);
    });
    
    document.getElementById('results-count').innerText = `${count} results found`;
    hljs.highlightAll();
}

window.onload = () => {
    loadProgress();
    initFilters();
    updateStats();
    
    // Small delay to allow CSS transitions to trigger
    setTimeout(() => {
        renderCards();
        let total = PROBLEMS.length;
        let solved = 0;
        for(let id in progressData) if(progressData[id].solved) solved++;
        let pct = total === 0 ? 0 : Math.round((solved/total)*100);
        document.getElementById('total-progress-bar').style.width = `${pct}%`;
    }, 100);
};

</script>
</body>
</html>
"""
    
    final_html = html_content.replace("// INSERT_DATA_HERE", data_str)
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(final_html)
    
if __name__ == "__main__":
    build()
