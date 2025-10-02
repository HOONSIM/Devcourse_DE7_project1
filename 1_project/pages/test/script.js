// 모든 버튼에 클릭 이벤트 등록
document.querySelectorAll('.button-container button').forEach(button => {
    button.addEventListener('click', () => {
        const targetId = button.getAttribute('data-target');
        const targetSection = document.getElementById(targetId);

        if (!targetSection) return; // 섹션이 없으면 종료

        smoothScrollTo(targetSection.offsetTop, 1000, () => {
            // 스크롤 종료 후 URL hash 업데이트
            window.history.pushState(null, null, `#${targetId}`);
        });
    });
});

// requestAnimationFrame 기반 커스텀 스크롤 (중복 클릭 방지 + 콜백)
let isScrolling = false;

function smoothScrollTo(targetY, duration, callback) {
    if (isScrolling) return; // 이미 스크롤 중이면 무시
    isScrolling = true;

    const startY = window.scrollY;
    const distance = targetY - startY;
    let startTime = null;

    function animation(currentTime) {
        if (!startTime) startTime = currentTime;
        const timeElapsed = currentTime - startTime;
        const progress = Math.min(timeElapsed / duration, 1);

        // easeOutQuart: 끝으로 갈수록 천천히
        const ease = 1 - Math.pow(1 - progress, 4);
        window.scrollTo(0, startY + distance * ease);

        if (progress < 1) {
            requestAnimationFrame(animation);
        } else {
            isScrolling = false;
            if (callback) callback(); // 스크롤 종료 콜백
        }
    }

    requestAnimationFrame(animation);
}
