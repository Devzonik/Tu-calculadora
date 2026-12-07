(function () {
  UI.bind("calc", function () {
    var kg = TC.dec(UI.val("weight")), cm = TC.dec(UI.val("height"));
    if (cm > 0 && cm < 3) cm *= 100; /* permite escribir 1,75 */
    if (!(kg >= 20 && kg <= 400)) return "Escribe un peso entre 20 y 400 kg.";
    if (!(cm >= 100 && cm <= 250)) return "Escribe una altura entre 100 y 250 cm.";
    var r = TC.bmi(kg, cm);
    UI.set("main", UI.num(r.value, 1));
    UI.set("category", r.category);
    UI.set("range", UI.num(r.min, 1) + " – " + UI.num(r.max, 1) + " kg");
    var pos = Math.min(100, Math.max(0, (r.value - 15) / (40 - 15) * 100));
    UI.$("marker").style.left = pos + "%";
  });
})();
