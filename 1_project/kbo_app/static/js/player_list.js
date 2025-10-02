document.addEventListener("DOMContentLoaded", () => {
    const yearSelect = document.getElementById("year-select");
    const teamSelect = document.getElementById("team-select");
    const positionSelect = document.getElementById("position-select");
    const searchInput = document.getElementById("player-search");
    const searchBtn = document.getElementById("search-btn");
    const tableBody = document.getElementById("player-table-body");

    function fetchPlayers() {
        const year = yearSelect.value;
        const team = teamSelect.value;
        const position = positionSelect.value;
        const name = searchInput.value.trim();

        // Django view와 연결되는 API endpoint
        fetch(`/api/players?year=${year}&team=${team}&position=${position}&name=${name}`)
            .then(res => res.json())
            .then(data => {
                tableBody.innerHTML = "";
                data.forEach(player => {
                    tableBody.innerHTML += `
                        <tr>
                            <td>${player.rank}</td>
                            <td>${player.name}</td>
                            <td>${player.team}</td>
                            <td>${player.position}</td>
                            <td>${player.stat1}</td>
                            <td>${player.stat2}</td>
                            <td>${player.stat3}</td>
                            <td>${player.stat4}</td>
                        </tr>
                    `;
                });
            });
    }

    yearSelect.addEventListener("change", fetchPlayers);
    teamSelect.addEventListener("change", fetchPlayers);
    positionSelect.addEventListener("change", fetchPlayers);
    searchBtn.addEventListener("click", fetchPlayers);
});
