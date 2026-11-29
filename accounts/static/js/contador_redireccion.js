document.addEventListener("DOMContentLoaded", () => {
    const contadorEl = document.getElementById("countdown");
    if (!contadorEl) return;

    const urlDestino = contadorEl.dataset.redirectUrl;
    let segundos = parseInt(contadorEl.textContent, 10) || 4;

    const intervalo = setInterval(() => {
        segundos--;
        contadorEl.textContent = segundos;

        if (segundos <= 0) {
            clearInterval(intervalo);
            if (urlDestino) {
                window.location.href = urlDestino;
            }
        }
    }, 1000);
});