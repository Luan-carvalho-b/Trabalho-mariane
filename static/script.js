let currentSlide = 0;
const images = document.querySelectorAll('#carouselImages img');
function showSlide(index) {
    if (index < 0) currentSlide = images.length - 1;
    else if (index >= images.length) currentSlide = 0;
    else currentSlide = index;
    document.getElementById('carouselImages').style.transform = `translateX(-${currentSlide * 100}%)`;
}
function moveSlide(step) {
    showSlide(currentSlide + step);
}
setInterval(() => moveSlide(1), 5000);
showSlide(0);