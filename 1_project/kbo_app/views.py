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

def team_matchup(request):
    return render(request, 'team_matchup.html') # 구단 상대 정보

def ranking_change(request):
    return render(request, 'ranking_change.html') # 순위 변경 창