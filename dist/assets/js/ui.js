(function () {
  "use strict";
  var UI = {};
  var eur = new Intl.NumberFormat("es-ES", { style: "currency", currency: "EUR", useGrouping: "always" });
  UI.eur = function (n) { return eur.format(n); };
  UI.num = function (n, d) {
    return new Intl.NumberFormat("es-ES", { maximumFractionDigits: d === undefined ? 2 : d, useGrouping: "always" }).format(n);
  };
  UI.$ = function (id) { return document.getElementById(id); };
  UI.set = function (id, text) { var el = UI.$(id); if (el) el.textContent = text; };
  UI.val = function (id) { return UI.$(id).value; };
  /* Ejecuta el cálculo al cargar, al escribir y al pulsar el botón */
  UI.bind = function (formId, run) {
    var f = UI.$(formId);
    var go = function () {
      var error = run();
      var box = UI.$("calc-error"), out = UI.$("results");
      box.textContent = error || "";
      box.hidden = !error;
      out.classList.toggle("is-stale", !!error);
    };
    f.addEventListener("input", go);
    f.addEventListener("change", go);
    f.addEventListener("click", function (e) { if (e.target.closest("[data-recalc]")) go(); });
    f.addEventListener("submit", function (e) {
      e.preventDefault(); go();
      UI.$("results").scrollIntoView({ block: "nearest", behavior: "smooth" });
    });
    go();
  };
  UI.table = function (id, rows) {
    var body = UI.$(id);
    body.textContent = "";
    rows.forEach(function (cells) {
      var tr = document.createElement("tr");
      cells.forEach(function (c) { var td = document.createElement("td"); td.textContent = c; tr.appendChild(td); });
      body.appendChild(tr);
    });
  };
  window.UI = UI;
})();
