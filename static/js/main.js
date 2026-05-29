let allPokemon = [];
let currentFormat = 'doubles';
const TYPE_CLASS_MAP = {
    '一般': 'normal', '火': 'fire', '水': 'water', '电': 'electric',
    '草': 'grass', '冰': 'ice', '格斗': 'fighting', '毒': 'poison',
    '地面': 'ground', '飞行': 'flying', '超能力': 'psychic', '虫': 'bug',
    '岩石': 'rock', '幽灵': 'ghost', '龙': 'dragon', '恶': 'dark',
    '钢': 'steel', '妖精': 'fairy'
};
document.addEventListener('DOMContentLoaded', () => {
    fetch('/api/pokemon/list')
        .then(r => r.json())
        .then(data => { allPokemon = data; })
        .catch(() => { console.warn('宝可梦列表加载失败'); });
    const input = document.getElementById('pokeInput');
    const suggestions = document.getElementById('suggestions');
    input.addEventListener('input', () => {
        const val = input.value.trim();
        if (!val) { suggestions.style.display = 'none'; return; }
        const lowerVal = val.toLowerCase();
        const filtered = allPokemon.filter(p =>
            p.en.toLowerCase().includes(lowerVal) ||
            p.cn.includes(val) ||
            p.label.toLowerCase().includes(lowerVal)
        ).slice(0, 10);
        if (filtered.length === 0) { suggestions.style.display = 'none'; return; }
        suggestions.innerHTML = filtered.map(p => `
            <div class="suggestion-item" data-en="${p.en}" data-cn="${p.cn}">
                <span class="cn">${p.cn}</span>
                <span class="en">${p.en}</span>
            </div>
        `).join('');
        suggestions.style.display = 'block';
        document.querySelectorAll('.suggestion-item').forEach(item => {
            item.addEventListener('click', () => {
                input.value = item.dataset.cn;
                suggestions.style.display = 'none';
            });
        });
    });
    document.addEventListener('click', (e) => {
        if (!e.target.closest('.input-wrap')) {
            suggestions.style.display = 'none';
        }
    });
    document.querySelectorAll('.format-toggle button').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('.format-toggle button').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentFormat = btn.dataset.format;
        });
    });
    document.getElementById('analyzeBtn').addEventListener('click', analyze);
    input.addEventListener('keypress', (e) => { if (e.key === 'Enter') analyze(); });
});
function analyze() {
    const name = document.getElementById('pokeInput').value.trim();
    if (!name) { alert('请输入宝可梦名称'); return; }
    document.getElementById('loading').classList.remove('hidden');
    document.getElementById('result').classList.add('hidden');
    fetch('/api/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, format: currentFormat })
    })
    .then(r => r.json())
    .then(data => {
        document.getElementById('loading').classList.add('hidden');
        if (data.error) { alert(data.error); return; }
        render(data);
    })
    .catch(err => {
        document.getElementById('loading').classList.add('hidden');
        alert('请求失败：' + err.message);
    });
}
function render(data) {
    const container = document.getElementById('result');
    container.classList.remove('hidden');
    const typeHtml = data.types.map(t => {
        const cls = TYPE_CLASS_MAP[t] || 'normal';
        return `<span class="type-tag type-${cls}">${t}</span>`;
    }).join('');
    const maxStat = 180;
    const statsHtml = Object.entries(data.stats).map(([k, v]) => {
        const pct = Math.min((v / maxStat) * 100, 100);
        let barColor = '#409eff';
        if (v >= 120) barColor = '#f5222d';
        else if (v >= 90) barColor = '#faad14';
        return `
            <div class="stat-item">
                <div class="stat-name">${k}</div>
                <div class="stat-value">${v}</div>
                <div class="stat-bar">
                    <div class="stat-bar-inner" style="width:${pct}%;background:${barColor}"></div>
                </div>
            </div>
        `;
    }).join('');
    const weakHtml = data.weaknesses.length
        ? data.weaknesses.map(w => `<span class="badge badge-weak">${w.type} x${w.mult}</span>`).join('')
        : '<span style="color:#909399;font-size:13px;">无显著弱点</span>';
    const resistHtml = data.resistances.length
        ? data.resistances.map(r => `<span class="badge badge-resist">${r.type} x${r.mult}</span>`).join('')
        : '<span style="color:#909399;font-size:13px;">无显著抗性</span>';
    const immuneHtml = data.immunities.length
        ? data.immunities.map(i => `<span class="badge badge-immune">${i.type} x0</span>`).join('')
        : '';
    const movesHtml = data.recommended_moves.map(m => `
        <tr>
            <td><strong>${m.name_cn}</strong><br><small style="color:#909399">${m.name}</small></td>
            <td>${m.power}</td>
            <td>${m.accuracy}</td>
            <td>${m.pp}</td>
            <td>${m.type}</td>
            <td><span class="move-category cat-${m.category}">${m.category}</span></td>
            <td class="reason-text">${m.reason}</td>
        </tr>
    `).join('');
    const teamHtml = data.team_suggestions.length
        ? data.team_suggestions.map(s => {
            const typeTags = s.cover_types.map(t => {
                const cls = TYPE_CLASS_MAP[t] || 'normal';
                return `<span class="type-tag type-${cls}">${t}</span>`;
            }).join('');
            return `<div class="team-suggestion">队伍弱<strong>${s.weak_type}</strong>（x${s.weak_mult}），建议搭配 ${typeTags} 属性队友联防</div>`;
        }).join('')
        : '<p style="color:#909399;font-size:13px;">属性防守均衡，无明显弱点需联防</p>';
    container.innerHTML = `
        <div class="card">
            <div class="info-header">
                <h2>${data.name_cn} <small style="color:#909399;font-size:15px;font-weight:400">${data.name_en}</small></h2>
                <div class="types">${typeHtml}</div>
            </div>
            <div class="stats-grid">${statsHtml}</div>
            <div class="total-stats">种族值总和：${data.total_stats}</div>
        </div>
        <div class="card"><div class="card-title">弱点</div><div class="type-badges">${weakHtml}</div></div>
        <div class="card"><div class="card-title">抗性</div><div class="type-badges">${resistHtml}</div></div>
        ${data.immunities.length ? `<div class="card"><div class="card-title">免疫</div><div class="type-badges">${immuneHtml}</div></div>` : ''}
        <div class="card">
            <div class="card-title">推荐技能（${data.format === 'doubles' ? '双打' : '单打'}）</div>
            <div style="overflow-x:auto">
                <table>
                    <thead><tr><th>技能</th><th>威力</th><th>命中</th><th>PP</th><th>属性</th><th>分类</th><th>推荐理由</th></tr></thead>
                    <tbody>${movesHtml}</tbody>
                </table>
            </div>
        </div>
        <div class="card"><div class="card-title">队友联防建议</div>${teamHtml}</div>
    `;
}
