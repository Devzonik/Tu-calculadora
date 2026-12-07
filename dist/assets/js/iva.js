(function () {
  var $ = UI.$;
  UI.bind("calc", function () {
    var amount = TC.money(UI.val("amount"));
    var rate = UI.val("rate") === "otro" ? TC.dec(UI.val("custom")) : Number(UI.val("rate"));
    $("custom-wrap").hidden = UI.val("rate") !== "otro";
    if (!(amount >= 0)) return "Escribe un importe válido, por ejemplo 1.250,50.";
    if (!(rate >= 0)) return "Escribe un porcentaje de IVA válido.";
    var mode = document.querySelector('input[name="mode"]:checked').value;
    var r = mode === "add" ? TC.addVat(amount, rate) : TC.removeVat(amount, rate);
    UI.set("main-label", mode === "add" ? "Precio con IVA" : "Precio sin IVA");
    UI.set("main", UI.eur(mode === "add" ? r.total : r.net));
    UI.set("net", UI.eur(r.net)); UI.set("vat", UI.eur(r.vat)); UI.set("total", UI.eur(r.total));
    UI.set("vat-label", "IVA (" + UI.num(rate) + " %)");
  });
})();
