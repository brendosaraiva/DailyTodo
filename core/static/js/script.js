// Carrossel simples
let slides = document.querySelectorAll('.slide');
let index = 0;

setInterval(() => {
    slides[index].classList.remove('active');
    index = (index + 1) % slides.length;
    slides[index].classList.add('active');
}, 3000);

// Popup equipe
document.getElementById("teamForm")?.addEventListener("submit", function(e) {
    e.preventDefault();

    let codigo = Math.random().toString(36).substring(2, 8).toUpperCase();
    document.getElementById("codigo").innerText = codigo;

    document.getElementById("popup").style.display = "block";
});

function fecharPopup() {
    document.getElementById("popup").style.display = "none";
}