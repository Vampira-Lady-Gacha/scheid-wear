/* Painel: confirmações e nova cor na grade de estoque. */
(() => {
  "use strict";

  document.querySelectorAll("form[data-confirmar]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      if (!confirm(form.dataset.confirmar)) e.preventDefault();
    });
  });

  // Publicar leva alguns segundos: trava os botões para não enviar duas vezes.
  document.querySelectorAll("form[data-publicar]").forEach((form) => {
    form.addEventListener("submit", () => {
      document.querySelectorAll("form[data-publicar] button").forEach((b) => {
        b.disabled = true;
        b.textContent = "Publicando…";
      });
    });
  });

  document.querySelectorAll("[data-confirmar-botao]").forEach((botao) => {
    botao.addEventListener("click", (e) => {
      if (!confirm(botao.dataset.confirmarBotao)) e.preventDefault();
    });
  });

  const grade = document.querySelector("[data-grade-form]");
  if (grade) {
    const corpo = grade.querySelector("[data-linhas-cor]");
    const modelo = grade.querySelector("[data-modelo-cor]");
    grade.querySelector("[data-nova-cor]").addEventListener("click", () => {
      const indice = corpo.children.length;
      const linha = modelo.content.firstElementChild.cloneNode(true);
      linha.querySelectorAll("[data-nome]").forEach((campo) => {
        campo.name = campo.dataset.nome.replace("__I__", String(indice));
      });
      corpo.append(linha);
      linha.querySelector('input[type="text"]').focus();
    });
  }
})();
