
document.addEventListener('DOMContentLoaded', () => {

    const team_colors = {"LG": "#AB263E","두산": "#131230","한화": "#F27222",
    "KIA": "#E8002B","SSG": "#B52F38","KT": "#4B4C4F","키움": "#701527",
    "NC": "#1D487D","롯데": "#68ACE3","삼성": "#002F87"
    };

    const teamHeader = document.getElementById("teamHeader");
    const teamSelect = document.getElementById('teamSelect');
    const yearSelect = document.getElementById('yearSelect');
    const teamSummary = document.getElementById("teamSummary")
    const teamLogo = document.getElementById("teamLogo");
    const teamName = document.getElementById("teamName");
    const teamHome = document.getElementById("teamHome");
    const teamRank = document.getElementById("teamRank");
    const defenseDescription = document.getElementById('defenseDescription');
    const attackChart = document.getElementById("attackChart");
    const defenseChart = document.getElementById("defenseChart");

    function loadCharts() {
        const team = teamSelect.value;
        const year = yearSelect.value;

        // 팀 선택이 안된 경우 초기화하기
        if (!team || !year) {
            teamSummary.style.display = "none";
            teamLogo.style.display = "none";
            teamHome.innerHTML = "";
            teamRank.innerHTML = "";
            attackChart.style.display = "none";
            defenseChart.style.display = "none";
            defenseDescription.style.display = 'none';

            teamHeader.style.backgroundColor = "#ffffff";
            return;
        } else {
            // 선택한 팀이 있으면 다시 보여야 함
            attackChart.style.display = "block";
            defenseChart.style.display = "block";
        }

        console.log(`🔍 선택된 팀: ${team}`);
        console.log(`🔍 선택된 연도: ${year}`);

        // 팀 정보 영역 보이기
        teamSummary.style.display = "flex";

        if (team_colors[team]) {
            teamHeader.style.backgroundColor = team_colors[team];
        } else {
            teamHeader.style.backgroundColor = "#ffffff"; // 기본 흰색
        }

        //Django API 호출
        fetch(`/get_team_summary/?team=${team}&year=${year}`)
            .then(response => {
                if(!response.ok) throw new Error(`서버 오류: ${response.status}`);
                return response.json();
            })
            .then(data => {
                if (data.error) {
                    teamSummary.innerHTML = data.error;
                    teamRank.innerHTML = "";
                    return;
                }

                // 이미지 파일 적용
                if (data.img_name) {
                    teamLogo.src = `/static/images/emblem/emblem_${data.img_name}.png`;
                    teamLogo.style.display = "block";
                } else {
                    teamLogo.style.display = "none";
                }

                // 팀 정보 표시
                teamName.innerHTML = data.fullname;
                teamHome.innerHTML = `<div><strong>연고지</strong> | ${data.region}</div>
                                <div><strong>홈구장</strong> | ${data.home_stadium}</div>`;
                // teamRank.innerHTML = `${data.rank}위`;

                // let rankHtml = `<div class="rank-year">${year}`;

                // // 1위 + 2025년 제외 시 우승 문구 추가
                // if (year != 2025 && data.rank === 1) {
                //     rankHtml += ` <span style="color:#E8002B; margin-left:5px;">🏆 한국시리즈 우승</span>`;
                // }

                // rankHtml += `</div>`;

                // // rank-number 문자열
                // let rankNumberText = `${data.rank}위`;

                // // 2025년 순위가 필요하면 왼쪽에 추가
                // if (year != 2025 && data.rank2025 !== undefined) {
                //     rankNumberText = `2025: ${data.rank2025}위 | ${rankNumberText}`;
                // }

                // // 최종 innerHTML 설정
                // teamRank.innerHTML = rankHtml + `<div class="rank-number">${rankNumberText}</div>`;

                // 2025년 순위
                let rank2025Html = "";
                if (year != 2025 && data.rank2025 !== undefined) {
                    rank2025Html = `
                    <div class="rank2025-container">
                        <div class="rank-year-2025">2025</div>
                        <div class="rank-number-2025">${data.rank2025}위</div>
                    </div>`;
                }

                // 선택된 연도와 우승정보
                let yearchampionHtml = `<div class="year-champion-container">`;

                if (year != 2025 && data.rank === 1) {
                    yearchampionHtml += `<div class="champion">🏆 한국시리즈 우승</div>`;
                }

                yearchampionHtml += `<div class="selected-year">${year}</div>`;
                yearchampionHtml += `</div>`;

                // 선택된 연도의 순위
                let selectedRankHtml = `<div class="selected-rank">${data.rank}위</div>`;

                // 최종 rank부분의 innerHTML
                teamRank.innerHTML = `
                <div class="rank-2025">${rank2025Html}</div>
                <div class="rank-selected">
                    ${yearchampionHtml}
                    ${selectedRankHtml}
                </div>
                `;
                
                // 공격&수비 차트 시각화 표시
                fetch(`/get_metrics_data?team=${team}&year=${year}`)
                    .then(response => {
                        if (!response.ok) throw new Error(`서버 오류: ${response.status}`);
                        return response.json();
                    })                    
                    .then(data => {
                        const attackData = JSON.parse(data.attack_chart);
                        const defenseData = JSON.parse(data.defense_chart);

                        Plotly.newPlot('attackChart', attackData.data, attackData.layout);
                        Plotly.newPlot('defenseChart', defenseData.data, defenseData.layout);
                        
                        // 수비지표 렌더링 후 문구 표시
                        defenseDescription.style.display = 'block';
                    }) // fetch 2
                    .catch(err => console.error("차트 로드 중 오류:", err));
            }) // fetch 1
            .catch(error => console.error("팀 정보 로드 중 오류:", error));
    }
    // 이벤트 바인딩
    teamSelect.addEventListener('change', loadCharts);
    yearSelect.addEventListener('change', loadCharts);
});