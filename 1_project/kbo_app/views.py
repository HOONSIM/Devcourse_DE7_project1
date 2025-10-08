import json
from pathlib import Path
from django.shortcuts import render
from django.http import JsonResponse
import pandas as pd

# 구다혜 추가
import pandas as pd
import os
import plotly
import plotly.graph_objects as go
from django.conf import settings
from django.http import JsonResponse 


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

# 팀 색상 설정 - 모든 함수 공통 사용 # 다혜
# team_colors = {"LG": "#F56496","두산": "#C2C2C2","한화": "#F75B0C",
# "KIA": "#D91A27","SSG": "#FFB81C","KT": "#6E6D6D","키움": "#6E1D2A",
# "NC": "#B3986B","롯데": "#6CACE4","삼성": "#074CA1"}

# csv 로드 함수(다혜)
def load_data(filename):
    # csv 폴더 경로 지정
    csv_path = os.path.join(settings.BASE_DIR, 'data_set', filename)
    df = pd.read_csv(csv_path)
    return df

# 구단 정보 (다혜)
def get_team_summary(request):
    # 구단 정보 csv 불러오기
    team_summary = load_data('team_summary.csv')
    team_attack_all = load_data('team_attack_all.csv')
    team_rank = team_attack_all[['연도','팀명','순위']].copy()
    team_rank_2025 = team_rank[team_rank['연도'] == 2025]
    #team_rank['연도'] = team_rank['연도'].astype(int)

    team = request.GET.get('team')
    year = request.GET.get('year')

    if not team:
        return JsonResponse({'error': '팀 정보가 없습니다.'}, status = 400)
    
    try:
        year = int(year)
    except ValueError:
        return JsonResponse({'error': '연도 값이 올바르지 않습니다.'}, status = 400)

    # 한 팀의 정보만 불러오기
    team_summary = team_summary[team_summary['팀명'] == team]
    # 한 팀의 해당 연도의 순위만 불러오기
    team_rank = team_rank[(team_rank['팀명'] == team) & (team_rank['연도'] == year)]
    print(team_rank)
    print(team_summary)

    # 전체 정보 merge
    team_row = team_rank.merge(team_summary, on='팀명', how ='left')
    print(team_row)

    if team_row.empty :
        return JsonResponse({'error': '해당 팀 정보를 찾을 수 없습니다.'}, status = 404)
    
    info = team_row.iloc[0]
    print(info)
    result = {
        'fullname': info['팀전체명'],
        'home_stadium': info['홈구장'],
        'region':info['연고지'],
        'rank':int(info['순위']),
        'rank2025' : int(team_rank_2025[team_rank_2025['팀명'] == team].iloc[0]['순위']),
        'img_name': info['팀ID'] if pd.notnull(info['팀ID']) else None
    }
    return JsonResponse(result)

# 구단 공격/수비 지표 HTML 렌더링(team,year) (다혜)
def team_metrics(request):
    teams = ['LG','한화','SSG','삼성','NC','KT','롯데','KIA','두산','키움']
    years = [2021, 2022, 2023, 2024, 2025]

    return render(request, 'team_metrics.html', {'teams': teams, 'years':years})

# AJAX 요청 처리 : 공격/수비 차트 json 반환 (다혜)
def get_metrics_data(request):
    team = request.GET.get('team')
    year = request.GET.get('year')

    # 공격지표 csv 불러오기
    team_attack_all = load_data('team_attack_all.csv')
    team_attack_ratio = load_data('team_attack_ratio.csv')

    # 수비지표 csv 불러오기
    team_defense_all = load_data('team_defense_all.csv')
    team_defense_ratio = load_data('team_defense_ratio.csv')
    
    # year 필터링
    if year :
        year = int(year)
        team_attack_all = team_attack_all[team_attack_all['연도'] == int(year)]
        team_attack_ratio = team_attack_ratio[team_attack_ratio['연도'] == int(year)]
        team_defense_all = team_defense_all[team_defense_all['연도'] == int(year)]
        team_defense_ratio = team_defense_ratio[team_defense_ratio['연도'] == int(year)]

    if team not in team_attack_ratio['팀명'].values :
        return JsonResponse({'error':'팀을 찾을 수 없습니다.'})
    
    # 공격 지표 value 처리
        # 원래 값(text 표출)
    team_attack_row = team_attack_all[team_attack_all['팀명'] == team].iloc[0,:9]
        # 지표로 사용할 값(min-max -> range)
    attack_row_ratio = team_attack_ratio[team_attack_ratio['팀명'] == team].iloc[0,2:]
    attack_metrics = team_attack_ratio.columns[2:]

    # 공격 지표 시각화 생성

        # 시각화에서 끝선 연결 안되는 문제 해결
    attack_r = attack_row_ratio.values.tolist()
    attack_theta = attack_metrics.tolist()
    attack_r.append(attack_r[0])
    attack_theta.append(attack_theta[0])
        # 첫번째 컬럼 값 표출
    text = [f"{col}: {team_attack_row[col]}" for col in attack_metrics]
    text.append(text[0])

    fig_attack = go.Figure()
    fig_attack.add_trace(go.Scatterpolar(
        r = attack_r,
        theta = attack_theta,
        fill = 'toself',
        name = f"{team} 공격 ({year})",
        line = dict(color = team_colors[team]),
        # opacity = 0.7,
        hovertemplate = "<b>%{text}</b><br>비율: %{r:.2f}<extra></extra>",
        text = text,
        hoverlabel = dict(font =dict(family = "KBO-light", size = 14))
    ))
    set_chart_layout(fig_attack, f"{team} 공격 지표 ({year})", width=600)

    # 수비 지표 value 처리
        # 원래 값(text 표출)
    team_defense_row = team_defense_all[team_defense_all['팀명'] == team].iloc[0]
        # 지표로 사용할 값(min-max -> range)
    defense_row_ratio = team_defense_ratio[team_defense_ratio['팀명'] == team].iloc[0, 2:]
    defense_metrics = team_defense_ratio.columns[2:]

    # 수비 지표 시각화 생성

        # 시각화에서 끝선 연결 안되는 문제 해결
    defense_r = defense_row_ratio.values.tolist()
    defense_theta = defense_metrics.tolist()
    defense_r.append(defense_r[0])
    defense_theta.append(defense_theta[0])

        # 첫번째 컬럼 값 표출
    text = [f"{col}: {team_defense_row[col]}" for col in defense_metrics]
    text.append(text[0])

    fig_defense = go.Figure()
    fig_defense.add_trace(go.Scatterpolar(
        r=defense_r,
        theta=defense_theta,
        fill='toself',
        name=f"{team} 수비 ({year})",
        line=dict(color=team_colors[team]),
        #opacity = 0.7,
        hovertemplate="<b>%{text}</b><br>비율: %{r:.2f}<extra></extra>",
        text=text,
        hoverlabel = dict(font =dict(family = "KBO-light", size = 14))
    ))
    set_chart_layout(fig_defense, f"{team} 수비 지표 ({year})",width=710)

    # === 3️⃣ PlotlyJSONEncoder 방식으로 직렬화 ===
    attack_json = json.dumps(fig_attack, cls=plotly.utils.PlotlyJSONEncoder)
    defense_json = json.dumps(fig_defense, cls=plotly.utils.PlotlyJSONEncoder)

    # === 4️⃣ 두 개 차트를 한 번에 반환 ===
    return JsonResponse({
        'attack_chart': attack_json,
        'defense_chart': defense_json
    })

# 레이더차트 레이아웃 설정
def set_chart_layout(fig, title, width, font_family = "KBO-Bold"):
    fig.update_layout(
        title = dict(
            text = title,
            x = 0.5, # 타이틀 위치 지정
        ),
        polar = dict(
            radialaxis = dict(
                tickfont = dict( # 축선 폰트
                    family = "KBO-light",
                    size = 13,
                    color = "#4F4F4F",
                    # shadow = auto
                ),
                visible = True,
                range = [0, 1],
                showline = False, # 축선 표시
                # linewidth = 2, # 축선 굵기
                gridcolor = "white", # 격자선 색상
                linecolor = "white", # 축선 색상
                tickvals = [0, 0.2, 0.4, 0.6, 0.8, 1] # 1까지 선 표시
                ),
            angularaxis = dict(
                tickfont = dict( # 축 이름 폰트
                    family = "KBO-medium",
                    size = 13,
                    color = "#002561"
                ),
                gridcolor = "white", #각 방향선 색상
                ),
                bgcolor = "#F2F2F2", # 배경
                gridshape = "linear", # 다각형 변경
        ),
        # plot_bgcolor = "black",
        font = dict(family = font_family, size = 14),
        showlegend=False, # 범례 표시 x
        height=600,
        width=width
    )
    return fig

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