// --- 팀 로고 매핑 ---
const TEAM_LOGO_MAP = {
    "LG": "emblem_LG.png", "KT": "emblem_KT.png", "두산": "emblem_OB.png",
    "KIA": "emblem_HT.png", "한화": "emblem_HH.png", "롯데": "emblem_LT.png",
    "NC": "emblem_NC.png", "삼성": "emblem_SS.png", "키움": "emblem_WO.png",
    "SSG": "emblem_SK.png", "SK": "emblem_SK.png"
};

// --- CSV 파일 설정 ---
const STATS_MAP = {
    hitter: { ranking_stat: 'AVG(타율)', ascending: false, csv: "/static/csv/team_hitter.csv" },
    pitcher: { ranking_stat: 'ERA(평균자책점)', ascending: true, csv: "/static/csv/team_pitcher.csv" },
    defense: { ranking_stat: 'E(실책)', ascending: true, csv: "/static/csv/team_defense.csv" },
    runner: { ranking_stat: 'SB(도루성공)', ascending: false, csv: "/static/csv/team_runner.csv" }
};

let currentType = 'hitter';
let currentYear = 2025;
let ALL_DATA = {};

// --- CSV 불러오기 ---
function loadCSV(type, callback) {
    Papa.parse(STATS_MAP[type].csv, {
        download: true,
        header: true,
        dynamicTyping: true,
        complete: function(results) {
            ALL_DATA[type] = results.data.filter(d => d['팀명'] !== '합계' && Object.values(d).some(v => v !== null && v !== ''));
            callback();
        }
    });
}

// --- 대시보드 렌더링 ---
function renderDashboard() {
    const rawData = ALL_DATA[currentType];
    const typeStats = STATS_MAP[currentType];
    const rankingStat = typeStats.ranking_stat;
    const ascending = typeStats.ascending;

    if (!rawData || rawData.length === 0) return;

    const data = rawData.filter(d => d.연도 == currentYear);
    
    const filteredAndSortedData = data
        .filter(d => d['팀명'] !== '합계')
        .sort((a, b) => {
            const valA = parseFloat(a[rankingStat]) || Infinity;
            const valB = parseFloat(b[rankingStat]) || Infinity;
            return ascending ? valA - valB : valB - valA;
        });

    renderTop5(filteredAndSortedData.slice(0, 5), rankingStat);
    renderRankingTable(filteredAndSortedData);
    updateHeatmap();
}

// --- TOP5 카드 ---
function renderTop5(top5Data, rankingStat) {
    const container = document.getElementById('top5-display');
    container.innerHTML = '';
    const displayStatName = rankingStat.replace(/\(.*\)/, '');

    top5Data.forEach((team, index) => {
        const logoFileName = TEAM_LOGO_MAP[team['팀명']] || 'placeholder.png'; 
        
        container.innerHTML += `
            <div class="team-card">
                <h3>${index + 1}. ${team['팀명']}</h3>
                <img class="team-logo" src="/static/images/emblem/${logoFileName}" alt="${team['팀명']} 로고">
                <p><strong>${displayStatName}</strong>: ${team[rankingStat]}</p>
            </div>
        `;
    });
}

// --- 전체 팀 기록 테이블 ---
function renderRankingTable(data) {
    const table = document.getElementById('ranking-table');
    table.innerHTML = '';

    if (!data || data.length === 0) {
        table.innerHTML = '<tbody><tr><td colspan="20">데이터 없음</td></tr></tbody>';
        return;
    }

    const rankingStat = STATS_MAP[currentType].ranking_stat;
    const allKeys = Object.keys(data[0]);
    const columnsToDisplay = allKeys.filter(h => h !== '연도');
    
    let thead = '<thead><tr>';
    columnsToDisplay.forEach(h => {
        const isRankingMetric = h === rankingStat; 
        const className = isRankingMetric ? ' class="highlight-stat"' : '';
        const headerText = (h === '순위' || h === 'RANK') ? '순위' : h; 
        thead += `<th${className}>${headerText}</th>`;
    });
    thead += '</tr></thead>';
    table.innerHTML += thead;

    let tbody = '<tbody>';
    data.forEach((team, index) => {
        tbody += '<tr>';
        columnsToDisplay.forEach(h => {
            let value = (h === '순위' || h === 'RANK') ? (index + 1) : team[h];
            tbody += `<td>${value !== null ? value : '-'}</td>`;
        });
        tbody += '</tr>';
    });
    tbody += '</tbody>';
    table.innerHTML += tbody;
}

// --- 히트맵 이미지 업데이트 ---
function updateHeatmap() {
    const heatmapImage = document.getElementById('heatmapImage');
    const filePath = `/static/images/heatmaps/${currentYear}_${currentType}.png`;
    heatmapImage.src = filePath;
}

// --- 초기 실행 ---
document.addEventListener('DOMContentLoaded', () => {
    const yearSelect = document.getElementById('year-select');
    [2021, 2022, 2023, 2024, 2025].forEach(year => {
        const option = document.createElement('option');
        option.value = year;
        option.textContent = `${year}년`;
        yearSelect.appendChild(option);
    });
    currentYear = 2025;
    yearSelect.value = currentYear;

    document.querySelectorAll('.tab-controls button').forEach(button => {
        button.addEventListener('click', e => {
            document.querySelector('.tab-controls .active').classList.remove('active');
            e.target.classList.add('active');
            currentType = e.target.dataset.type;
            if (ALL_DATA[currentType]) {
                renderDashboard();
            } else {
                loadCSV(currentType, renderDashboard);
            }
        });
    });

    yearSelect.addEventListener('change', e => {
        currentYear = parseInt(e.target.value);
        renderDashboard();
    });

    // 초기 데이터 로딩
    loadCSV(currentType, renderDashboard);
});
