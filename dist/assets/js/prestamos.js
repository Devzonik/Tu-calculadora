(function () {
  UI.bind("calc", function () {
    var p = TC.money(UI.val("principal")), rate = TC.dec(UI.val("rate"));
    var term = TC.dec(UI.val("term")), unit = UI.val("unit");
    var feePct = UI.val("fee").trim() === "" ? 0 : TC.dec(UI.val("fee"));
    var months = Math.round(unit === "years" ? term * 12 : term);
    if (!(p > 0)) return "Escribe el importe del préstamo.";
    if (!(rate >= 0 && rate <= 100)) return "El TIN debe estar entre 0 y 100 %.";
    if (!(months >= 1 && months <= 600)) return "El plazo debe estar entre 1 mes y 50 años.";
    if (!(feePct >= 0 && feePct < 50)) return "Revisa la comisión de apertura.";
    var rows = TC.schedule(p, rate, months), pay = rows[0].payment;
    var interest = rows.reduce(function (s, r) { return s + r.interest; }, 0), fee = p * feePct / 100;
    UI.set("main", UI.eur(pay));
    UI.set("interest", UI.eur(interest));
    UI.set("fee-out", UI.eur(fee));
    UI.set("total", UI.eur(p + interest + fee));
    UI.set("tae", UI.num(TC.tae(p, fee, pay, months)) + " %");
    var years = [];
    for (var i = 0; i < rows.length; i += 12) {
      var block = rows.slice(i, i + 12);
      years.push([
        String(i / 12 + 1),
        UI.eur(block.reduce(function (s, r) { return s + r.payment; }, 0)),
        UI.eur(block.reduce(function (s, r) { return s + r.interest; }, 0)),
        UI.eur(block.reduce(function (s, r) { return s + r.principal; }, 0)),
        UI.eur(block[block.length - 1].balance)
      ]);
    }
    UI.table("amort", years);
  });
})();
