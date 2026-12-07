(function () {
  var dims = {
    cubo: ["Lado"], ortoedro: ["Largo", "Ancho", "Alto"], cilindro: ["Radio", "Altura"],
    esfera: ["Radio"], cono: ["Radio de la base", "Altura"], piramide: ["Largo de la base", "Ancho de la base", "Altura"]
  };
  UI.bind("calc", function () {
    var shape = UI.val("shape"), labels = dims[shape], unit = UI.val("unit"), values = [];
    for (var i = 0; i < 3; i++) {
      var wrap = UI.$("d" + i + "-wrap");
      wrap.hidden = i >= labels.length;
      if (i < labels.length) {
        UI.set("d" + i + "-label", labels[i]);
        var v = TC.dec(UI.val("d" + i));
        if (!(v > 0)) return "Escribe una medida mayor que cero en «" + labels[i] + "».";
        values.push(v);
      }
    }
    var raw = TC.volume(shape, values[0], values[1], values[2]);
    var m3 = raw * Math.pow(TC.unitToM[unit], 3);
    function fmt(n) { return n !== 0 && Math.abs(n) < 0.001 ? n.toExponential(3).replace(".", ",") : UI.num(n, 3); }
    UI.set("main", fmt(m3 * 1000) + " L");
    UI.set("m3", fmt(m3) + " m³");
    UI.set("cm3", fmt(m3 * 1e6) + " cm³");
    UI.set("own", fmt(raw) + " " + unit + "³");
    UI.set("gal", fmt(m3 * 264.172052) + " gal (EE. UU.)");
  });
})();
