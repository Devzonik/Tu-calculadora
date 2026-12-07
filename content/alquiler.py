from .helpers import *

inputs = ('<fieldset class="group"><legend>Comprar</legend>'
  + field("price", "Precio de la vivienda", "220000", "€") + field("downPct", "Entrada", "20", "%")
  + field("rate", "Interés de la hipoteca", "3", "%") + field("loanYears", "Plazo de la hipoteca", "30", "años")
  + field("buyCostPct", "Impuestos y gastos de compra", "11", "%") + field("ownerPct", "Gastos anuales de propietario", "1,5", "%", hint="IBI, comunidad, seguro y mantenimiento, sobre el valor de la casa")
  + '</fieldset><fieldset class="group"><legend>Alquilar</legend>'
  + field("rent", "Alquiler mensual", "950", "€") + field("rentUpPct", "Subida anual del alquiler", "2,5", "%")
  + '</fieldset><fieldset class="group"><legend>Supuestos</legend>'
  + field("horizon", "Años que vivirás allí", "10", "años") + field("growthPct", "Revalorización anual de la vivienda", "2", "%")
  + field("returnPct", "Rentabilidad anual de tus ahorros", "4", "%") + field("sellCostPct", "Gastos al vender", "4", "%")
  + '</fieldset>')

PAGE = dict(
 key="alquiler", slug="alquilar-o-comprar", name="Alquilar o comprar (rent vs buy)", symbol="⌂", category="finanzas",
 keyword="rent vs buy calculator", js="alquiler",
 title="Rent vs Buy Calculator: ¿alquilar o comprar casa?",
 description="Rent vs buy calculator en español: compara alquilar o comprar vivienda con hipoteca, gastos, revalorización e inversión del ahorro, año por año.",
 h1="Rent vs buy calculator: ¿es mejor alquilar o comprar?",
 lead="Compara el patrimonio que tendrías comprando una vivienda o alquilando e invirtiendo la diferencia.",
 card="Compara patrimonio comprando o alquilando.",
 calc=calc(inputs, "Resultado", row("Cuota de la hipoteca", "mortgage") + row("Dinero inicial para comprar", "upfront") + row("Patrimonio si compras", "buy") + row("Patrimonio si alquilas", "rentw") + row("Comprar empata en el", "be"), "Comparar", '<span class="screen-sub" id="sub"></span>')
   + '<details class="data"><summary>Ver evolución año por año</summary><div class="table-wrap"><table><thead><tr><th scope="col">Año</th><th scope="col">Comprando</th><th scope="col">Alquilando</th></tr></thead><tbody id="years"></tbody></table></div></details>',
 body='''
<h2>Qué compara la rent vs buy calculator</h2>
<p>Comparar solo la cuota de la hipoteca con el alquiler da una respuesta engañosa. Esta herramienta calcula el <strong>patrimonio neto</strong> al final del periodo en dos escenarios:</p>
<ul>
<li><strong>Comprar:</strong> valor de la vivienda, menos gastos de venta y deuda pendiente.</li>
<li><strong>Alquilar:</strong> el dinero de la entrada y los gastos de compra invertido desde el primer día.</li>
</ul>
<p>Cada mes, quien paga menos invierte la diferencia. Así ambos escenarios gastan lo mismo y la comparación es justa.</p>
<h2>Gastos de comprar una vivienda en España</h2>
''' + table(["Concepto", "Referencia orientativa"], [
   ["Entrada", "Suele pedirse al menos el 20 % del precio"],
   ["Vivienda de segunda mano", "ITP, entre el 4 % y el 13 % según comunidad y situación"],
   ["Vivienda nueva", "10 % de IVA más Actos Jurídicos Documentados"],
   ["Notaría, registro y gestoría", "Alrededor del 1 % al 2 %"],
   ["Gastos anuales", "IBI, comunidad, seguro de hogar y mantenimiento"]]) + '''
<p>Comprueba el tipo de ITP de tu comunidad antes de decidir. Para una vivienda nueva puedes <a href="{url:iva}">calcular el IVA</a> sobre el precio.</p>
<h2>Cuándo suele convenir comprar</h2>
<ul>
<li>Vas a quedarte muchos años: los gastos de compra y venta se reparten.</li>
<li>El alquiler en tu zona es alto en relación con el precio de venta.</li>
<li>Tienes ahorro para la entrada sin quedarte sin colchón de emergencia.</li>
</ul>
<h2>Cuándo suele convenir alquilar</h2>
<ul>
<li>Puedes cambiar de ciudad o de trabajo en pocos años.</li>
<li>El precio de venta es muy alto comparado con el alquiler.</li>
<li>Puedes invertir de forma constante lo que no gastas en la compra.</li>
</ul>
<h2>Límites del cálculo</h2>
<p>El resultado depende mucho de la revalorización y de la rentabilidad que supongas, y nadie puede garantizarlas. No se incluyen impuestos sobre ganancias, deducciones ni cambios del tipo de interés. Prueba varios escenarios, incluido uno pesimista.</p>
<p>Para ver el detalle de los intereses de la hipoteca usa la <a href="{url:prestamos}">loan calculator</a>, y revisa tu capacidad de pago con el <a href="{url:irpf}">cálculo del sueldo neto 2026</a>.</p>
''',
 faqs=[
  ("¿Es tirar el dinero pagar un alquiler?", "No necesariamente. Comprar también tiene costes que no se recuperan: intereses, impuestos, comunidad y mantenimiento. Lo que importa es comparar el patrimonio final."),
  ("¿A partir de cuántos años compensa comprar?", "Depende de precios, alquiler, interés y revalorización. La calculadora muestra el año de empate con tus datos."),
  ("¿Qué revalorización debo poner?", "Prueba con valores prudentes, entre 0 % y 3 %, y observa cuánto cambia la conclusión."),
  ("¿Qué es la rentabilidad de los ahorros?", "Es lo que esperas ganar al año si inviertes la entrada y la diferencia mensual en lugar de ponerla en la vivienda."),
  ("¿Cuánto dinero necesito para comprar?", "Normalmente la entrada más los impuestos y gastos, es decir, alrededor del 30 % del precio en una compra con hipoteca del 80 %."),
 ],
 related=[("prestamos", "Loan calculator: cuota de la hipoteca"), ("irpf", "Sueldo neto con IRPF 2026"), ("volumen", "Calculadora de volumen para tu mudanza")],
 sources=[("Banco de España: Cliente bancario", "https://clientebancario.bde.es/")],
)
