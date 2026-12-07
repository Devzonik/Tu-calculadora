(function () {
  UI.bind("calc", function () {
    var gross = TC.money(UI.val("gross")), age = TC.dec(UI.val("age"));
    var kids = Number(UI.val("children")), under3 = Number(UI.val("under3"));
    if (!(gross > 0 && gross <= 10000000)) return "Escribe tu salario bruto anual.";
    if (!(age >= 16 && age <= 100)) return "Escribe una edad entre 16 y 100 años.";
    if (under3 > kids) return "Los hijos menores de 3 años no pueden superar el total de hijos.";
    var situation = Number(UI.val("situation"));
    if (situation === 1 && kids === 0) return "La situación 1 (monoparental) requiere al menos un hijo.";
    var r = TC.irpf({ gross: gross, age: age, children: kids, under3: under3, situation: situation,
                      contract: UI.val("contract"), fullChildren: UI.$("full").checked });
    var pays = Number(UI.val("pays"));
    var monthly = gross / pays * (1 - r.rate / 100) - r.ss / 12;
    UI.set("main", UI.eur(monthly));
    UI.set("rate", UI.num(r.rate) + " %");
    UI.set("tax", UI.eur(r.tax));
    UI.set("ss", UI.eur(r.ss));
    UI.set("net", UI.eur(r.net));
    UI.$("extra-row").hidden = pays !== 14;
    UI.set("extra", UI.eur(gross / pays * (1 - r.rate / 100)));
    UI.$("low").hidden = !(r.lowIncome > 0);
    UI.set("low-amount", UI.eur(r.lowIncome));
  });
})();
