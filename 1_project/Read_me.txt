모든 폴더는 root폴더(1_project)에 존재해야 함

1_project





.gitignore: 가상환경시 무시해야하는 목록
db.sqlite3: 
requirements: 실행 시 필요한 모듈 종류

kbo_app 폴더
_static
__css 폴더: 각 페이지 별 css파일들 저장
__images 폴더: 이미지 파일 들(각 페이지에 따라 폴더 제작 후 사용 요망)
__js 폴더: 각 페이지 별 js파일들 저장

_templates: html 파일 저장
__base.html: 네비게이션 바 관련
__home.html: 메인 페이지
__ranking_change: 팀 순위 변동 페이지

_urls.py: url 저장 관리

_views.py: 웹 이동 시 함수 관리

kbo_project 폴더
_settings.py: 대부분 건드리면 안됨, 내부에서 아래 코드 부분만 가능
#############################
ROOT_URLCONF = "kbo_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / 'kbo_app' / 'templates'],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
WSGI_APPLICATION = "kbo_project.wsgi.application"
#############################