import json
from pathlib import Path
from django.shortcuts import render

BASE_DIR = Path(__file__).resolve().parent.parent

def home(request):
    ranking_file = BASE_DIR / "data_set" / "ranking.json"
    
    # JSON 파일 읽기
    with open(ranking_file, encoding="utf-8") as f:
        teams = json.load(f)

    context = {
        "teams": teams
    }
    return render(request, "home.html", context)


def team_info(request):
    return render(request, 'team_info.html')  # 구단 정보

def team_metrics(request):
    return render(request, 'team_metrics.html') # 구단 지표

def team_matchup(request): # 구단별 상대 정보
    teams = [
        'LG', '두산', 'SSG', 'KT', 'NC', 'KIA', '롯데', '삼성', '한화', '키움'
    ]

    logo = {
        'LG' : 'LG', '두산' : 'OB', 'SSG' : 'SK', 'KT' : 'KT', 'NC' : 'NC', 
        'KIA' : 'HT', '롯데' : 'LT', '삼성' : 'SS', '한화' : 'HH', '키움' : 'WO'
    }

    selected_team1 = request.GET.get('team1')
    selected_team2 = request.GET.get('team2')

    image_url = None
    if selected_team1 and selected_team2:
        image_url = f"images/hoon_team_matchup/{selected_team1}_{selected_team2}.png"

    teams_with_logo = [{'team': t, 'code': logo[t]} for t in teams]
    selected_code1 = logo.get(selected_team1)
    selected_code2 = logo.get(selected_team2)

    return render(request, 'team_matchup.html', {
        'teams': teams,
        'selected_team1': selected_team1,
        'selected_team2': selected_team2,
        'image_url': image_url,
        'logo' : logo,
        'teams_with_logo': teams_with_logo,
        'selected_code1': selected_code1,
        'selected_code2': selected_code2,
    })

def ranking_change(request):
    return render(request, 'ranking_change.html') # 순위 변경 창