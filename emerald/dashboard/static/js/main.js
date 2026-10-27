// Emerald Bot Dashboard - Main JavaScript with Socket.IO

const socket = io();

let currentData = {
    bot_status: 'disconnected',
    server_count: 0,
    user_count: 0,
    module_count: 0,
    guilds: [],
    modules: [],
    logs: [],
    user: null
};

// ============================================================
// SOCKET.IO EVENTS
// ============================================================

socket.on('connect', () => {
    console.log('Connected to Emerald dashboard');
    updateStatus('connected');
});

socket.on('disconnect', () => {
    console.log('Disconnected from Emerald dashboard');
    updateStatus('disconnected');
});

socket.on('bot_status', data => {
    currentData.bot_status = data.status;
    currentData.server_count = data.server_count;
    currentData.user_count = data.user_count;
    currentData.module_count = data.module_count;
    updateDashboard();
});

socket.on('guild_update', data => {
    if (data.action === 'add') {
        currentData.guilds.push(data.guild);
    } else if (data.action === 'remove') {
        currentData.guilds = currentData.guilds.filter(g => g.id !== data.guild_id);
    }
    if (document.querySelector('#guilds-page').classList.contains('active')) {
        renderGuilds();
    }
});

socket.on('module_update', data => {
    if (data.action === 'load') {
        const existing = currentData.modules.findIndex(m => m.name === data.module);
        if (existing >= 0) {
            currentData.modules[existing].loaded = true;
        } else {
            currentData.modules.push({ name: data.module, loaded: true });
        }
    } else if (data.action === 'unload') {
        const idx = currentData.modules.findIndex(m => m.name === data.module);
        if (idx >= 0) {
            currentData.modules[idx].loaded = false;
        }
    }
    if (document.querySelector('#modules-page').classList.contains('active')) {
        renderModules();
    }
});

socket.on('log_update', data => {
    currentData.logs.push(data);
    if (currentData.logs.length > 100) {
        currentData.logs = currentData.logs.slice(-100);
    }
    if (document.querySelector('#logs-page').classList.contains('active')) {
        renderLogs();
    }
});

socket.on('settings_update', data => {
    if (data.prefix) document.getElementById('botPrefix').value = data.prefix;
    if (data.status) document.getElementById('botStatus').value = data.status;
    if (data.log_level) document.getElementById('logLevel').value = data.log_level;
    if (data.timeout) document.getElementById('commandTimeout').value = data.timeout;
});

socket.on('user_update', data => {
    currentData.user = data;
    renderUserProfile();
});

// ============================================================
// DASHBOARD UPDATES
// ============================================================

function updateStatus(status) {
    const dot = document.querySelector('.status-dot');
    const text = document.getElementById('botStatusText');
    
    dot.style.background = status === 'online' || status === 'connected' ? 'var(--success)' : 'var(--destructive)';
    dot.style.boxShadow = status === 'online' || status === 'connected' ? '0 0 8px var(--success)' : '0 0 8px var(--destructive)';
    text.textContent = status === 'online' || status === 'connected' ? 'Online' : 'Offline';
}

function updateDashboard() {
    document.getElementById('serverCount').textContent = formatNumber(currentData.server_count);
    document.getElementById('userCount').textContent = formatNumber(currentData.user_count);
    document.getElementById('moduleCount').textContent = currentData.module_count;
    updateStatus(currentData.bot_status);
}

function formatNumber(num) {
    if (num >= 1000000) return (num / 1000000).toFixed(1) + 'M';
    if (num >= 1000) return (num / 1000).toFixed(1) + 'K';
    return num.toString();
}

// ============================================================
// PAGE NAVIGATION
// ============================================================

const pages = document.querySelectorAll('.page');
const navItems = document.querySelectorAll('.nav-item');
const pageTitles = {
    'dashboard': { title: 'Dashboard', subtitle: 'Overview of your Emerald Bot' },
    'guilds': { title: 'Servers', subtitle: 'Manage your Discord servers' },
    'modules': { title: 'Modules', subtitle: 'Manage your bot modules and configurations' },
    'analytics': { title: 'Analytics', subtitle: 'Usage statistics and insights' },
    'settings': { title: 'Settings', subtitle: 'Configure your Emerald Bot' },
    'logs': { title: 'Bot Logs', subtitle: 'Real-time bot logs and events' },
    'profile': { title: 'Profile', subtitle: 'Your account information' },
    'help': { title: 'Help', subtitle: 'Documentation and support' }
};

navItems.forEach(item => {
    item.addEventListener('click', () => {
        const page = item.dataset.page;
        
        navItems.forEach(nav => nav.classList.remove('active'));
        item.classList.add('active');
        
        pages.forEach(p => p.classList.remove('active'));
        document.getElementById(`${page}-page`).classList.add('active');
        
        const title = pageTitles[page] || { title: page.charAt(0).toUpperCase() + page.slice(1), subtitle: '' };
        document.getElementById('pageTitle').textContent = title.title;
        document.getElementById('pageSubtitle').textContent = title.subtitle;
        
        // Load page data
        switch(page) {
            case 'guilds': renderGuilds(); break;
            case 'modules': renderModules(); break;
            case 'settings': loadSettings(); break;
        }
    });
});

// ============================================================
// RENDER FUNCTIONS
// ============================================================

function renderGuilds() {
    const container = document.getElementById('guildList');
    if (!currentData.guilds || currentData.guilds.length === 0) {
        container.innerHTML = '<div class="guild-item"><div class="guild-info"><div class="guild-name">No servers found</div></div></div>';
        return;
    }
    
    container.innerHTML = currentData.guilds.map(guild => `
        <div class="guild-item">
            <div class="guild-icon">
                <i class="fas fa-server"></i>
            </div>
            <div class="guild-info">
                <div class="guild-name">${escapeHtml(guild.name || 'Unknown')}</div>
                <div class="guild-members">${guild.member_count || 0} members</div>
            </div>
            <div class="guild-status">
                <span class="badge badge-primary">Connected</span>
            </div>
        </div>
    `).join('');
}

function renderModules() {
    const container = document.getElementById('moduleList');
    if (!currentData.modules || currentData.modules.length === 0) {
        container.innerHTML = '<div class="module-item"><div class="module-info"><h3>Loading modules...</h3></div></div>';
        return;
    }
    
    container.innerHTML = currentData.modules.map(module => `
        <div class="module-item">
            <div class="module-info">
                <h3>${escapeHtml(module.name || 'Unknown')}</h3>
                <p>${escapeHtml(module.description || 'No description')}</p>
            </div>
            <label class="module-toggle">
                <input type="checkbox" ${module.loaded ? 'checked' : ''} onchange="toggleModule('${escapeHtml(module.name)}', this.checked)">
                <span class="toggle-slider"></span>
            </label>
        </div>
    `).join('');
}

function renderLogs() {
    const container = document.getElementById('logContainer');
    if (!currentData.logs || currentData.logs.length === 0) {
        container.innerHTML = '<div class="log-line"><span class="log-time">[N/A]</span><span class="log-level log-info">[INFO]</span><span class="log-message">No logs yet</span></div>';
        return;
    }
    
    container.innerHTML = currentData.logs.slice().reverse().map(log => `
        <div class="log-line">
            <span class="log-time">${escapeHtml(log.time || '')}</span>
            <span class="log-level log-${escapeHtml(log.level || 'info')}">[${escapeHtml(log.level || 'info').toUpperCase()}]</span>
            <span class="log-message">${escapeHtml(log.message || '')}</span>
        </div>
    `).join('');
    container.scrollTop = 0;
}

function renderUserProfile() {
    if (!currentData.user) return;
    document.getElementById('profileName').textContent = currentData.user.username || 'Unknown';
    const avatar = document.querySelector('.user-avatar');
    if (avatar && currentData.user.avatar) {
        avatar.src = currentData.user.avatar;
    }
}

function loadSettings() {
    fetch('/api/settings')
        .then(r => r.json())
        .then(data => {
            if (data.prefix) document.getElementById('botPrefix').value = data.prefix;
            if (data.status) document.getElementById('botStatus').value = data.status;
            if (data.log_level) document.getElementById('logLevel').value = data.log_level;
            if (data.timeout) document.getElementById('commandTimeout').value = data.timeout;
        })
        .catch(err => console.error('Failed to load settings:', err));
}

// ============================================================
// ACTIONS
// ============================================================

function toggleModule(moduleName, enabled) {
    fetch(`/api/modules/${encodeURIComponent(moduleName)}`, {
        method: enabled ? 'POST' : 'DELETE'
    })
    .then(r => r.json())
    .then(data => {
        console.log(`Module ${moduleName} ${enabled ? 'loaded' : 'unloaded'}:`, data);
    })
    .catch(err => console.error('Failed to toggle module:', err));
}

function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ============================================================
// EVENT LISTENERS
// ============================================================

document.getElementById('refreshBtn').addEventListener('click', () => {
    socket.emit('refresh_data');
});

document.getElementById('clearLogsBtn').addEventListener('click', () => {
    fetch('/api/logs', { method: 'DELETE' })
        .then(r => r.json())
        .then(data => {
            currentData.logs = [];
            renderLogs();
        })
        .catch(err => console.error('Failed to clear logs:', err));
});

document.getElementById('settingsForm')?.addEventListener('submit', e => {
    e.preventDefault();
    const settings = {
        prefix: document.getElementById('botPrefix').value,
        status: document.getElementById('botStatus').value,
        log_level: document.getElementById('logLevel').value,
        timeout: parseInt(document.getElementById('commandTimeout').value)
    };
    
    fetch('/api/settings', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(settings)
    })
    .then(r => r.json())
    .then(data => {
        console.log('Settings saved:', data);
        socket.emit('refresh_data');
    })
    .catch(err => console.error('Failed to save settings:', err));
});

// Initialize charts
document.addEventListener('DOMContentLoaded', () => {
    // Request initial data from server
    socket.emit('get_data');
    
    // Initialize charts if they exist
    initCharts();
});

function initCharts() {
    const serverGrowthCtx = document.getElementById('serverGrowthChart');
    if (serverGrowthCtx) {
        new Chart(serverGrowthCtx, {
            type: 'line',
            data: {
                labels: Array.from({length: 30}, (_, i) => `${30-i}d`),
                datasets: [{
                    label: 'Servers',
                    data: Array(30).fill(0).map(() => Math.floor(Math.random() * 50) + 100),
                    borderColor: 'var(--primary)',
                    backgroundColor: 'rgba(82, 183, 137, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { grid: { display: false }, ticks: { display: false } },
                    x: { grid: { display: false }, ticks: { display: false } }
                }
            }
        });
    }
    
    const messageActivityCtx = document.getElementById('messageActivityChart');
    if (messageActivityCtx) {
        new Chart(messageActivityCtx, {
            type: 'bar',
            data: {
                labels: Array.from({length: 24}, (_, i) => `${i}h`),
                datasets: [{
                    label: 'Messages',
                    data: Array(24).fill(0).map(() => Math.floor(Math.random() * 100)),
                    backgroundColor: 'var(--primary)',
                    borderRadius: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { grid: { display: false }, ticks: { display: false } },
                    x: { grid: { display: false }, ticks: { display: false } }
                }
            }
        });
    }
    
    const commandUsageCtx = document.getElementById('commandUsageChart');
    if (commandUsageCtx) {
        new Chart(commandUsageCtx, {
            type: 'line',
            data: {
                labels: Array.from({length: 24}, (_, i) => `${i}h`),
                datasets: [{
                    label: 'Commands',
                    data: Array(24).fill(0).map(() => Math.floor(Math.random() * 50)),
                    borderColor: 'var(--info)',
                    backgroundColor: 'rgba(74, 159, 255, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { grid: { display: false }, ticks: { display: false } },
                    x: { grid: { display: false }, ticks: { display: false } }
                }
            }
        });
    }
    
    const topModulesCtx = document.getElementById('topModulesChart');
    if (topModulesCtx) {
        new Chart(topModulesCtx, {
            type: 'doughnut',
            data: {
                labels: ['Leveling', 'Moderation', 'Music', 'Fun', 'Utility'],
                datasets: [{
                    data: [30, 25, 20, 15, 10],
                    backgroundColor: ['var(--primary)', 'var(--info)', 'var(--warning)', 'var(--success)', 'var(--danger)']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { position: 'bottom' } }
            }
        });
    }
}
