/* Tu Calculadora: funciones de cálculo (sin dependencias). */
(function (root) {
  "use strict";
  var TC = {};

  /* Importes: admite 1.234,56 / 1234.56 / 1.500 (mil quinientos) */
  TC.money = function (v) {
    var s = String(v).replace(/[\s€$%]/g, "");
    if (s === "") return NaN;
    if (s.indexOf(",") > -1) s = s.replace(/\./g, "").replace(",", ".");
    else if (/^-?[1-9]\d{0,2}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, "");
    return /^-?\d*\.?\d+$|^-?\d+\.$/.test(s) ? Number(s) : NaN;
  };
  /* Decimales (cuotas, tipos, medidas): coma o punto son decimales */
  TC.dec = function (v) {
    var s = String(v).replace(/[\s%]/g, "").replace(",", ".");
    return /^[+-]?(\d+\.?\d*|\.\d+)$/.test(s) ? Number(s) : NaN;
  };

  /* ---------- IVA ---------- */
  TC.addVat = function (net, rate) { var vat = net * rate / 100; return { net: net, vat: vat, total: net + vat }; };
  TC.removeVat = function (total, rate) { var net = total / (1 + rate / 100); return { net: net, vat: total - net, total: total }; };
  TC.settleVat = function (sales, purchases, previous) {
    var out = 0, inp = 0;
    sales.forEach(function (r) { out += r.base * r.rate / 100; });
    purchases.forEach(function (r) { inp += r.base * r.rate / 100; });
    return { output: out, input: inp, previous: previous || 0, result: out - inp - (previous || 0) };
  };

  /* ---------- Préstamos (sistema francés) ---------- */
  TC.payment = function (principal, annualRate, months) {
    var r = annualRate / 1200;
    if (r === 0) return principal / months;
    return principal * r / (1 - Math.pow(1 + r, -months));
  };
  TC.schedule = function (principal, annualRate, months) {
    var pay = TC.payment(principal, annualRate, months), r = annualRate / 1200, bal = principal, rows = [];
    for (var m = 1; m <= months; m++) {
      var interest = bal * r, cap = pay - interest;
      bal = Math.max(0, bal - cap);
      rows.push({ month: m, payment: pay, interest: interest, principal: cap, balance: bal });
    }
    return rows;
  };
  /* TAE con comisión de apertura descontada del capital recibido */
  TC.tae = function (principal, fee, pay, months) {
    var received = principal - fee;
    if (!(received > 0) || pay * months <= received) return 0;
    var lo = 0, hi = 1;
    for (var i = 0; i < 100; i++) {
      var mid = (lo + hi) / 2;
      var pv = mid === 0 ? pay * months : pay * (1 - Math.pow(1 + mid, -months)) / mid;
      if (pv > received) lo = mid; else hi = mid;
    }
    return (Math.pow(1 + lo, 12) - 1) * 100;
  };

  /* ---------- IMC ---------- */
  TC.bmi = function (kg, cm) {
    var m = cm / 100, v = kg / (m * m), r = Math.round(v * 10) / 10, cat;
    if (r < 18.5) cat = "Bajo peso";
    else if (r < 25) cat = "Peso normal";
    else if (r < 30) cat = "Sobrepeso";
    else if (r < 35) cat = "Obesidad grado I";
    else if (r < 40) cat = "Obesidad grado II";
    else cat = "Obesidad grado III";
    return { value: v, category: cat, min: 18.5 * m * m, max: 24.9 * m * m };
  };

  /* ---------- Volumen (resultado en unidades cúbicas de entrada) ---------- */
  TC.volume = function (shape, a, b, c) {
    switch (shape) {
      case "cubo": return a * a * a;
      case "ortoedro": return a * b * c;
      case "cilindro": return Math.PI * a * a * b;
      case "esfera": return 4 / 3 * Math.PI * a * a * a;
      case "cono": return Math.PI * a * a * b / 3;
      case "piramide": return a * b * c / 3;
    }
    return NaN;
  };
  TC.unitToM = { mm: 0.001, cm: 0.01, m: 1, "in": 0.0254, ft: 0.3048 };

  /* ---------- Apuestas (cuota decimal) ---------- */
  TC.toDecimalOdds = function (value, format) {
    var s = String(value).trim();
    if (format === "fraccional") {
      var p = s.split("/");
      if (p.length !== 2) return NaN;
      var n = TC.dec(p[0]), d = TC.dec(p[1]);
      return n > 0 && d > 0 ? n / d + 1 : NaN;
    }
    if (format === "americana") {
      var a = TC.dec(s);
      if (!(Math.abs(a) >= 100)) return NaN;
      return a > 0 ? a / 100 + 1 : 100 / -a + 1;
    }
    var v = TC.dec(s);
    return v > 1 ? v : NaN;
  };
  TC.bet = function (stake, odds) {
    var total = odds.reduce(function (acc, o) { return acc * o; }, 1);
    return { odds: total, ret: stake * total, profit: stake * total - stake, prob: 100 / total };
  };
  TC.margin = function (odds) { return (odds.reduce(function (s, o) { return s + 1 / o; }, 0) - 1) * 100; };

  /* ---------- IRPF: retención 2026 (algoritmo AEAT, territorio común) ---------- */
  TC.IRPF = {
    ssRate: { indefinido: 0.065, temporal: 0.0655 },
    ssMaxAnnual: 5101.20 * 12,
    scale: [[12450, 0.19], [20200, 0.24], [35200, 0.30], [60000, 0.37], [300000, 0.45], [Infinity, 0.47]],
    exempt: { 1: [null, 17644, 18694], 2: [17197, 18130, 19262], 3: [15876, 16342, 16867] }
  };
  TC.scaleTax = function (base) {
    var prev = 0, tax = 0;
    for (var i = 0; i < TC.IRPF.scale.length && base > prev; i++) {
      var top = TC.IRPF.scale[i][0];
      tax += (Math.min(base, top) - prev) * TC.IRPF.scale[i][1];
      prev = top;
    }
    return tax;
  };
  TC.workReduction = function (rnt) {
    if (rnt <= 14852) return 7302;
    if (rnt <= 17673.52) return 7302 - 1.75 * (rnt - 14852);
    if (rnt < 19747.5) return 2364.34 - 1.14 * (rnt - 17673.52);
    return 0;
  };
  /* o: gross, contract, age, situation(1|2|3), children, under3, fullChildren */
  TC.irpf = function (o) {
    var gross = o.gross, kids = o.children || 0, situation = o.situation || 3;
    if (situation === 1 && kids === 0) situation = 3;
    var contract = o.contract || "indefinido";
    var ss = Math.min(gross, TC.IRPF.ssMaxAnnual) * TC.IRPF.ssRate[contract];
    var rnt = Math.max(0, gross - ss);
    var other = Math.min(2000, rnt);
    var reduction = TC.workReduction(rnt);
    var extra = kids > 2 ? 600 : 0;
    var base = Math.max(0, rnt - other - reduction - extra);

    var share = situation === 1 || o.fullChildren ? 1 : 0.5;
    var min = 5550;
    if (o.age >= 65) min += 1150;
    if (o.age >= 75) min += 1400;
    var amounts = [2400, 2700, 4000, 4500];
    for (var i = 0; i < kids; i++) min += amounts[Math.min(i, 3)] * share;
    min += Math.min(o.under3 || 0, kids) * 2800 * share;

    var quota = Math.max(0, TC.scaleTax(base) - TC.scaleTax(min));
    var limit = TC.IRPF.exempt[situation][Math.min(kids, 2)];
    if (gross <= limit) quota = 0;
    else if (gross <= 35200) quota = Math.min(quota, (gross - limit) * 0.43);

    var rate = gross > 0 ? Math.floor(quota / gross * 10000 + 1e-7) / 100 : 0;
    if (contract === "temporal" && rate < 2) rate = 2;
    var tax = gross * rate / 100;

    var lowIncome = 0;
    if (gross <= 17094) lowIncome = 590.89;
    else if (gross < 20048.45) lowIncome = 590.89 - 0.2 * (gross - 17094);

    return { ss: ss, base: base, minimum: min, rate: rate, tax: tax, net: gross - ss - tax, lowIncome: lowIncome };
  };

  /* ---------- Alquilar o comprar ---------- */
  TC.rentVsBuy = function (o) {
    var down = o.price * o.downPct / 100, loan = o.price - down;
    var n = o.loanYears * 12, mortgage = loan > 0 ? TC.payment(loan, o.rate, n) : 0;
    var upfront = down + o.price * o.buyCostPct / 100;
    var r = o.rate / 1200, inv = Math.pow(1 + o.returnPct / 100, 1 / 12) - 1;
    var bal = loan, renter = upfront, buyer = 0, value = o.price, rent = o.rent;
    var paidRent = 0, paidOwner = 0, years = [], breakEven = null;
    for (var y = 1; y <= o.horizon; y++) {
      for (var m = 0; m < 12; m++) {
        var pay = 0;
        if (bal > 0.005) {
          var interest = bal * r;
          pay = Math.min(mortgage, bal + interest);
          bal = bal + interest - pay;
        }
        var owner = pay + value * o.ownerPct / 1200;
        renter *= 1 + inv; buyer *= 1 + inv;
        if (owner > rent) renter += owner - rent; else buyer += rent - owner;
        paidRent += rent; paidOwner += owner;
      }
      value *= 1 + o.growthPct / 100;
      rent *= 1 + o.rentUpPct / 100;
      var buyWealth = value * (1 - o.sellCostPct / 100) - Math.max(0, bal) + buyer;
      years.push({ year: y, buy: buyWealth, rent: renter });
      if (breakEven === null && buyWealth >= renter) breakEven = y;
    }
    var last = years[years.length - 1];
    return { mortgage: mortgage, upfront: upfront, buy: last.buy, rent: last.rent,
             diff: last.buy - last.rent, breakEven: breakEven, years: years,
             paidRent: paidRent, paidOwner: paidOwner };
  };

  if (typeof module !== "undefined" && module.exports) module.exports = TC;
  else root.TC = TC;
})(this);
