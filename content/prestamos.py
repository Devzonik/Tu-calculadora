from .helpers import *

inputs = (field("principal", "Importe del préstamo", "10000", "€")
  + field("rate", "TIN (interés nominal anual)", "6", "%")
  + field("term", "Plazo", "5")
  + select("unit", "Plazo expresado en", [("years", "Años"), ("months", "Meses")], "years")
  + field("fee", "Comisión de apertura", "0", "%"))

rows = [[f"{es(p,0)} €"] + [f"{es(cuota(p, 7, m))} €" for m in (24, 48, 72, 96)] for p in (3000, 6000, 10000, 15000, 20000, 30000)]

PAGE = dict(
 key="prestamos", slug="calculadora-prestamos", name="Préstamos (loan calculator)", symbol="∑", category="finanzas",
 keyword="loan calculator", js="prestamos",
 title="Loan Calculator: calculadora de préstamos online",
 description="Loan calculator en español: calcula la cuota mensual, los intereses, la TAE y el cuadro de amortización de un préstamo personal o hipoteca. Gratis.",
 h1="Loan calculator: calculadora de préstamos en español",
 lead="Calcula la cuota mensual de tu préstamo, cuántos intereses pagarás y cómo baja la deuda año a año.",
 card="Cuota mensual, intereses, TAE y amortización.",
 calc=calc(inputs, "Cuota mensual", row("Intereses totales", "interest") + row("Comisión de apertura", "fee-out") + row("Coste total devuelto", "total") + row("TAE estimada", "tae"), "Calcular préstamo")
   + '<details class="data"><summary>Ver cuadro de amortización por años</summary><div class="table-wrap"><table><thead><tr><th scope="col">Año</th><th scope="col">Pagado</th><th scope="col">Intereses</th><th scope="col">Capital</th><th scope="col">Pendiente</th></tr></thead><tbody id="amort"></tbody></table></div></details>',
 body='''
<h2>Cómo funciona esta loan calculator</h2>
<p>La calculadora usa el <strong>sistema de amortización francés</strong>, el más habitual en España para préstamos personales e hipotecas: pagas la misma cuota todos los meses, con más intereses al principio y más capital al final.</p>
<p class="formula">Cuota = C × i ÷ (1 − (1 + i)<sup>−n</sup>)</p>
<p>Donde <em>C</em> es el capital, <em>i</em> el interés mensual (TIN ÷ 12) y <em>n</em> el número de meses.</p>
<h3>Ejemplo</h3>
<p>Un préstamo de 10.000 € a 5 años con un TIN del 6 % tiene una cuota de <strong>193,33 €</strong>. En total devuelves unos 11.599,68 €, de los que 1.599,68 € son intereses.</p>
<h2>TIN y TAE: la diferencia que importa al comparar</h2>
<p>El <strong>TIN</strong> es el precio del dinero. La <strong>TAE</strong> incluye además la frecuencia de pago y gastos como la comisión de apertura, así que sirve mejor para comparar ofertas con el mismo plazo. La TAE que ves aquí solo considera la comisión de apertura; seguros u otros productos vinculados la elevarían.</p>
<h2>Cuotas orientativas al 7 % TIN</h2>
''' + table(["Importe", "24 meses", "48 meses", "72 meses", "96 meses"], rows) + '''
<h2>Cómo pagar menos intereses</h2>
<ul>
<li><strong>Acorta el plazo</strong> si tu presupuesto lo permite: la cuota sube, pero el coste total baja.</li>
<li><strong>Compara por TAE</strong> y no solo por la cuota mensual.</li>
<li><strong>Amortiza anticipadamente</strong> cuando tengas ahorro, revisando antes la comisión que marque tu contrato.</li>
<li><strong>Revisa los productos vinculados</strong>: un TIN más bajo con un seguro caro puede salir peor.</li>
</ul>
<p>Antes de firmar, calcula cuánto te queda de sueldo con el <a href="{url:irpf}">cálculo del IRPF 2026</a>. Si el préstamo es para una casa, usa la <a href="{url:alquiler}">rent vs buy calculator</a> para ver si compensa comprar.</p>
''',
 faqs=[
  ("¿Sirve esta loan calculator para una hipoteca?", "Sí, para una hipoteca a tipo fijo. Introduce el capital, el TIN y el plazo en años. En hipotecas variables la cuota cambia en cada revisión."),
  ("¿Qué cuota puedo permitirme?", "Una referencia prudente es que el conjunto de tus deudas no supere el 30 % o 35 % de tus ingresos netos mensuales."),
  ("¿Qué es el sistema de amortización francés?", "Es el método de cuota constante: la proporción de intereses baja y la de capital sube con cada mensualidad."),
  ("¿Es mejor reducir cuota o plazo al amortizar?", "Reducir plazo suele ahorrar más intereses. Reducir cuota mejora tu margen mensual. Depende de tu situación."),
  ("¿La calculadora incluye seguros o notaría?", "No. Solo capital, intereses y comisión de apertura."),
  ("¿Pedís mis datos para calcular?", "No. No hay registro y las cifras se procesan en tu propio navegador."),
 ],
 related=[("alquiler", "Rent vs buy calculator"), ("irpf", "Calcula tu sueldo neto en 2026"), ("iva", "Calcular IVA")],
 sources=[("Banco de España: Cliente bancario", "https://clientebancario.bde.es/")],
)
