(function () {
  var fields = ["price", "downPct", "rate", "loanYears", "buyCostPct", "ownerPct", "growthPct", "sellCostPct", "rent", "rentUpPct", "returnPct", "horizon"];
  UI.bind("calc", function () {
    var o = {};
    for (var i = 0; i < fields.length; i++) {
      var id = fields[i], el = UI.$(id);
      o[id] = (id === "price" || id === "rent") ? TC.money(el.value) : TC.dec(el.value);
      var min = (id === "growthPct" || id === "rentUpPct" || id === "returnPct") ? -20 : 0;
      if (!(o[id] >= min)) return "Revisa el campo «" + el.labels[0].textContent + "».";
    }
    if (!(o.price > 0)) return "Escribe el precio de la vivienda.";
    if (o.downPct > 100) return "La entrada no puede superar el 100 %.";
    if (!(o.loanYears >= 1 && o.loanYears <= 40)) return "El plazo de la hipoteca debe estar entre 1 y 40 años.";
    o.horizon = Math.round(o.horizon);
    if (!(o.horizon >= 1 && o.horizon <= 40)) return "Los años de permanencia deben estar entre 1 y 40.";
    var r = TC.rentVsBuy(o);
    UI.set("main-label", r.diff >= 0 ? "Sale a cuenta comprar" : "Sale a cuenta alquilar");
    UI.set("main", UI.eur(Math.abs(r.diff)));
    UI.set("sub", "más de patrimonio al cabo de " + o.horizon + (o.horizon === 1 ? " año" : " años"));
    UI.set("mortgage", UI.eur(r.mortgage));
    UI.set("upfront", UI.eur(r.upfront));
    UI.set("buy", UI.eur(r.buy));
    UI.set("rentw", UI.eur(r.rent));
    UI.set("be", r.breakEven ? "Año " + r.breakEven : "No llega en el periodo");
    UI.table("years", r.years.map(function (y) { return [String(y.year), UI.eur(y.buy), UI.eur(y.rent)]; }));
  });
})();
