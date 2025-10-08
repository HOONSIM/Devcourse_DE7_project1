from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # KBO 홈
    path('team-info/', views.team_info, name='team_info'), # 구단 정보
    path('team-metrics/', views.team_metrics, name='team_metrics'), # 구단 지표(다혜)
    path('get_metrics_data/', views.get_metrics_data, name = 'get_metrics_data'), # 구단 지표데이터(다혜)
    path('get_team_summary/', views.get_team_summary, name = 'get_team_summary'), # 구단 요약 정보(다혜)
    path('team-matchup/', views.team_matchup, name='team_matchup'), # 구단 상대 정보
    path('ranking-change/', views.ranking_change, name='ranking_change'), # 순위 변경 창
    path('ranking-data/', views.ranking_data, name='ranking_data')        # JSON 데이터
]
