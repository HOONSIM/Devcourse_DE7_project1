document.addEventListener("DOMContentLoaded", () => {
    const slides = document.querySelectorAll(".carousel .slides img");
    const indicators = document.querySelectorAll(".visual-btn span");
    let current = 0;
    const total = slides.length;

    function showSlide(index) {
        slides.forEach((img, i) => {
            img.classList.toggle("active", i === index);
        });
        indicators.forEach((span, i) => {
            span.classList.toggle("on", i === index);
        });
        current = index;
    }

    indicators.forEach((span, i) => {
        span.addEventListener("click", () => showSlide(i));
    });

    setInterval(() => {
        let next = (current + 1) % total;
        showSlide(next);
    }, 5000);
});
