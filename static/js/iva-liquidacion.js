(function () {
  function read(prefix) {
    return [21, 10, 4].map(function (rate) {
      var raw = UI.val(prefix + rate).trim();
      return { rate: rate, base: raw === "" ? 0 : TC.money(raw) };
    });
  }
  UI.bind("calc", function () {
    var s = read("s"), p = read("p");
    var prev = UI.val("prev").trim() === "" ? 0 : TC.money(UI.val("prev"));
    if (s.concat(p).some(function (r) { return !(r.base >= 0); }) || !(prev >= 0)) return "Revisa los importes: solo números positivos.";
    var r = TC.settleVat(s, p, prev);
    UI.set("main-label", r.result >= 0 ? "IVA a ingresar" : "IVA a compensar");
    UI.set("main", UI.eur(Math.abs(r.result)));
    UI.set("out", UI.eur(r.output)); UI.set("inp", UI.eur(r.input)); UI.set("prv", UI.eur(r.previous));
  });
})();
