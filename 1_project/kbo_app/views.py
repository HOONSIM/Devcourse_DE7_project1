import json
from pathlib import Path
from django.shortcuts import render
from django.http import JsonResponse
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

# 2021~2025 CSV 모두 읽어서 합치기
dfs = []
for year in range(2021, 2026):
    csv_path = BASE_DIR / "data_set" / f"KBO_Team_Standings_{year}.csv"
    df_year = pd.read_csv(csv_path)
    df_year['날짜'] = pd.to_datetime(df_year['날짜'])
    df_year['순위'] = pd.to_numeric(df_year['순위'], errors='coerce')
    df_year['승률'] = pd.to_numeric(df_year['승률'], errors='coerce')
    df_year['연도'] = year
    dfs.append(df_year)

df = pd.concat(dfs, ignore_index=True)  # 전역 변수

# 팀 색상
TEAM_COLORS = {
    "LG": "#C30452",
    "두산": "#B2B2B2",
    "한화": "#FC4E00",
    "KIA": "#EA0029",
    "SSG": "#FFB81C",
    "KT": "#000000",
    "키움": "#570514",
    "NC": "#315288",
    "롯데": "#6CACE4",
    "삼성": "#074CA1"
}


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
    """순위 변경 페이지 렌더링"""
    return render(request, 'ranking_change.html')

def ranking_data(request):
    """
    GET 파라미터:
    - year: 연도 선택
    - start_date: 날짜 시작
    - end_date: 날짜 종료
    """
    year = request.GET.get("year")
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    df_filtered = df.copy()

    if year:
        df_filtered = df_filtered[df_filtered['연도'] == int(year)]
    if start_date:
        df_filtered = df_filtered[df_filtered['날짜'] >= pd.to_datetime(start_date)]
    if end_date:
        df_filtered = df_filtered[df_filtered['날짜'] <= pd.to_datetime(end_date)]

    df_filtered['color'] = df_filtered['팀명'].map(TEAM_COLORS)

    data = df_filtered.to_dict(orient="records")
    return JsonResponse(data, safe=False)