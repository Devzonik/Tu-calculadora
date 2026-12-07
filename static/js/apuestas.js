(function () {
  var $ = UI.$, list = $("legs");
  function addLeg(value) {
    var n = list.children.length + 1;
    if (n > 15) return;
    var row = document.createElement("div");
    row.className = "leg";
    row.innerHTML = '<label for="leg' + n + '">Cuota ' + n + '</label><input id="leg' + n + '" type="text" autocomplete="off">';
    row.querySelector("input").value = value || "";
    list.appendChild(row);
  }
  addLeg("1,80");
  $("add").addEventListener("click", function () { addLeg(""); });
  $("remove").addEventListener("click", function () { if (list.children.length > 1) list.lastElementChild.remove(); });
  var current = "decimal";
  function show(dec, format) {
    if (format === "decimal") return UI.num(dec, 2);
    if (format === "americana") return dec >= 2 ? "+" + Math.round((dec - 1) * 100) : String(Math.round(-100 / (dec - 1)));
    var n = Math.round((dec - 1) * 100), d = 100;
    var g = (function gcd(a, b) { return b ? gcd(b, a % b) : a; })(n, d);
    return n / g + "/" + d / g;
  }
  $("format").addEventListener("change", function () {
    var next = $("format").value;
    Array.prototype.forEach.call(list.querySelectorAll("input"), function (input) {
      var dec = TC.toDecimalOdds(input.value, current);
      if (dec) input.value = show(dec, next);
    });
    current = next;
  });
  UI.bind("calc", function () {
    var stake = TC.money(UI.val("stake")), format = UI.val("format"), odds = [];
    if (!(stake > 0)) return "Escribe el importe apostado.";
    var inputs = list.querySelectorAll("input");
    for (var i = 0; i < inputs.length; i++) {
      if (inputs[i].value.trim() === "") continue;
      var d = TC.toDecimalOdds(inputs[i].value, format);
      if (!d) return "La cuota " + (i + 1) + " no es válida para el formato " + format + ".";
      odds.push(d);
    }
    if (!odds.length) return "Añade al menos una cuota.";
    var r = TC.bet(stake, odds);
    UI.set("main", UI.eur(r.ret));
    UI.set("type", odds.length === 1 ? "Apuesta simple" : "Combinada de " + odds.length + " selecciones");
    UI.set("profit", UI.eur(r.profit));
    UI.set("odds", UI.num(r.odds, 2));
    UI.set("prob", UI.num(r.prob, 2) + " %");
  });
  var m = $("margin-form");
  function margin() {
    var a = [], ids = ["m1", "mx", "m2"];
    for (var i = 0; i < ids.length; i++) {
      var raw = $(ids[i]).value.trim();
      if (raw === "") continue;
      var d = TC.toDecimalOdds(raw, "decimal");
      if (!d) { UI.set("margin", "Revisa las cuotas"); return; }
      a.push(d);
    }
    UI.set("margin", a.length >= 2 ? UI.num(TC.margin(a), 2) + " %" : "Añade dos cuotas");
  }
  m.addEventListener("input", margin);
  m.addEventListener("submit", function (e) { e.preventDefault(); });
  margin();
})();
