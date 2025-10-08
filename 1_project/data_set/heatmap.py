import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

# === 한글 폰트 설정 (Mac 기준) ===
plt.rcParams['font.family'] = 'AppleGothic'
plt.rcParams['axes.unicode_minus'] = False

# ==============================
# 1. 저장 폴더 생성
# ==============================
os.makedirs("heatmaps", exist_ok=True)

# ==============================
# 2. CSV 로드
# ==============================
hitter = pd.read_csv("team_hitter.csv")
pitcher = pd.read_csv("team_pitcher.csv")
defense = pd.read_csv("team_defense.csv")
runner = pd.read_csv("team_runner.csv")

# ==============================
# 3. 데이터셋 매핑
# ==============================
data_map = {
    "hitter": hitter,
    "pitcher": pitcher,
    "defense": defense,
    "runner": runner
}

years = range(2021, 2026)

# ==============================
# 4. z-score 표준화
# ==============================
def z_score_standardize(df):
    return (df - df.mean()) / df.std()

# ==============================
# 5. 히트맵 생성 함수
# ==============================
def make_heatmap(df, category, year):
    df_year = df[(df['연도'] == year) & (df['팀명'] != '합계')].copy()
    df_year.set_index("팀명", inplace=True)

    numeric_cols = df_year.select_dtypes(include=['int64', 'float64']).columns.tolist()
    exclude_cols = ['연도', '경기', 'G', '순위', '랭킹', '순위(랭킹)']
    numeric_cols = [col for col in numeric_cols if col not in exclude_cols and df_year[col].std(skipna=True) > 0]

    if not numeric_cols:
        print(f"⚠️ {category} 데이터에서 {year}년 유효한 수치형 컬럼이 없습니다.")
        return

    df_z = z_score_standardize(df_year[numeric_cols])
    cmap = "RdYlGn"

    plt.figure(figsize=(len(numeric_cols) * 0.6, 6))
    sns.heatmap(
        df_z,
        annot=False,
        cmap=cmap,
        center=0,
        cbar_kws={'label': 'Z-score'},
        linewidths=0.3,
        linecolor='gray'
    )

    plt.title(f"{year}년 {category.upper()}", fontsize=14, fontweight='bold')
    plt.xlabel("지표")
    plt.ylabel("팀명")

    filename = f"heatmaps/{year}_{category}.png"
    plt.savefig(filename, bbox_inches="tight", dpi=300)
    plt.close()
    print(f"✅ 저장 완료: {filename}")

# ==============================
# 6. 실행
# ==============================
for year in years:
    for category, df in data_map.items():
        make_heatmap(df, category, year)
