// Fecha o menu de idioma ao clicar fora.
document.addEventListener("click", function (ev) {
  document.querySelectorAll("details.lsel[open]").forEach(function (d) {
    if (!d.contains(ev.target)) d.removeAttribute("open");
  });
});
