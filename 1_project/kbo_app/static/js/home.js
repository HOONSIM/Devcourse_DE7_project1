document.addEventListener("DOMContentLoaded", () => {
    const slides = document.querySelectorAll(".slides img");
    const buttons = document.querySelectorAll(".visual-btn span");
    let currentIndex = 0;

    function showSlide(index) {
        slides.forEach((img, i) => {
            img.classList.toggle("active", i === index);
            buttons[i].classList.toggle("on", i === index);
        });
        currentIndex = index;
    }

    // 인디케이터 클릭
    buttons.forEach((btn, index) => {
        btn.addEventListener("click", () => {
            showSlide(index);
        });
    });

    // 자동 슬라이드 (3초마다)
    setInterval(() => {
        let nextIndex = (currentIndex + 1) % slides.length;
        showSlide(nextIndex);
    }, 3000);
});
