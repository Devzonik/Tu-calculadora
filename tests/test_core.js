const assert = require("assert");
const TC = require("../static/js/core.js");
const near = (a, b, tol = 0.01) => assert.ok(Math.abs(a - b) <= tol, `${a} != ${b}`);
let n = 0; const t = (name, fn) => { fn(); n++; };

t("parse", () => { assert.strictEqual(TC.money("1.234,56"), 1234.56); assert.strictEqual(TC.money("1.500"), 1500);
  assert.strictEqual(TC.money("1234.56"), 1234.56); assert.strictEqual(TC.dec("3,5"), 3.5); assert.strictEqual(TC.dec("1.500"), 1.5);
  assert.ok(isNaN(TC.money("abc"))); assert.ok(isNaN(TC.money(""))); });
t("iva", () => { near(TC.addVat(100, 21).total, 121); near(TC.removeVat(121, 21).net, 100); near(TC.removeVat(121, 21).vat, 21); });
t("liquidacion", () => { const r = TC.settleVat([{base:10000,rate:21}], [{base:4000,rate:21}], 0); near(r.result, 1260); });
t("loan", () => { near(TC.payment(10000, 6, 60), 193.33); near(TC.payment(1200, 0, 12), 100);
  const s = TC.schedule(10000, 6, 60); near(s[59].balance, 0); near(TC.tae(10000, 0, s[0].payment, 60), 6.17); });
t("imc", () => { near(TC.bmi(70, 175).value, 22.86); assert.strictEqual(TC.bmi(70,175).category, "Peso normal");
  assert.strictEqual(TC.bmi(95,175).category, "Obesidad grado I"); });
t("volumen", () => { near(TC.volume("cilindro", 1, 2), 6.283, 0.001); near(TC.volume("esfera", 3), 113.097, 0.001);
  near(TC.volume("piramide", 3, 3, 5), 15); near(TC.volume("cono", 3, 4), 37.699, 0.001); });
t("bet", () => { const r = TC.bet(10, [1.8, 2]); near(r.ret, 36); near(r.profit, 26);
  near(TC.toDecimalOdds("5/2","fraccional"), 3.5); near(TC.toDecimalOdds("-200","americana"), 1.5);
  near(TC.toDecimalOdds("+150","americana"), 2.5); near(TC.margin([1.91,1.91]), 4.71); });
/* Cifras de referencia del algoritmo AEAT 2026 */
t("irpf 30000", () => { const r = TC.irpf({gross:30000, age:30, situation:3}); near(r.ss, 1950); near(r.base, 26050); near(r.rate, 16.42, 0.001); near(r.tax, 4926); });
t("irpf SMI", () => { const r = TC.irpf({gross:17094, age:30, situation:3}); near(r.rate, 3.06, 0.001); near(r.lowIncome, 590.89); });
t("irpf exento", () => { assert.strictEqual(TC.irpf({gross:15000, age:30, situation:3}).tax, 0); });
t("irpf hijos y tope", () => { const a = TC.irpf({gross:40000, age:35, situation:3}), b = TC.irpf({gross:40000, age:35, situation:3, children:2});
  assert.ok(b.rate < a.rate); near(TC.irpf({gross:100000, age:40, situation:3}).ss, 61214.4*0.065); });
t("alquiler", () => { const o = {price:200000,downPct:20,rate:3,loanYears:30,buyCostPct:10,ownerPct:1.5,growthPct:2,sellCostPct:4,rent:900,rentUpPct:3,returnPct:4,horizon:10};
  const r = TC.rentVsBuy(o); near(r.upfront, 60000); near(r.mortgage, 674.57); assert.strictEqual(r.years.length, 10);
  assert.ok(TC.rentVsBuy({...o, rent:300}).diff < r.diff); });
console.log("OK: " + n + " grupos de pruebas");
