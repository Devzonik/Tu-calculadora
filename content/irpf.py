from .helpers import *

inputs = (field("gross", "Salario bruto anual", "25000", "€")
  + select("pays", "Número de pagas", [("12", "12 pagas"), ("14", "14 pagas")], "12")
  + field("age", "Edad", "30", "años")
  + select("contract", "Tipo de contrato", [("indefinido", "Indefinido"), ("temporal", "Temporal (menos de un año)")])
  + select("situation", "Situación familiar", [("3", "Soltero/a, o casado/a con cónyuge que trabaja"), ("2", "Cónyuge con rentas de hasta 1.500 € al año"), ("1", "Monoparental con hijos a cargo")])
  + select("children", "Hijos a cargo", [(str(i), str(i)) for i in range(0, 6)])
  + select("under3", "De ellos, menores de 3 años", [(str(i), str(i)) for i in range(0, 6)])
  + '<label class="check"><input type="checkbox" id="full"> Computo los hijos por entero (no se reparten con otro progenitor)</label>')

salaries = [("15.000","0,00","0,00","1.168,75"),("18.000","5,07","912,60","1.326,45"),("20.000","8,86","1.772,00","1.410,67"),
 ("22.000","11,96","2.631,20","1.494,90"),("25.000","14,09","3.522,50","1.654,38"),("30.000","16,42","4.926,00","1.927,00"),
 ("35.000","18,08","6.328,00","2.199,75"),("40.000","19,36","7.744,00","2.471,33"),("50.000","22,40","11.200,00","2.962,50"),("60.000","24,44","14.664,00","3.453,00")]

PAGE = dict(
 key="irpf", slug="calculo-irpf-2026", name="Cálculo IRPF 2026", symbol="€", category="impuestos",
 keyword="calculo irpf 2026", js="irpf",
 title="Cálculo IRPF 2026: retención y sueldo neto",
 description="Cálculo IRPF 2026 con el algoritmo de retenciones de la AEAT: averigua tu porcentaje de retención, la Seguridad Social y el sueldo neto de cada mes.",
 h1="Cálculo IRPF 2026: retención de tu nómina y sueldo neto",
 lead="Calcula el porcentaje que te retienen en 2026 y lo que cobrarás limpio cada mes, en 12 o 14 pagas.",
 card="Retención 2026 y sueldo neto en 12 o 14 pagas.",
 calc=calc(inputs, "Sueldo neto por paga mensual",
   row("Tipo de retención", "rate") + row("IRPF retenido al año", "tax") + row("Seguridad Social al año", "ss") + row("Sueldo neto anual", "net")
   + '<div class="line" id="extra-row" hidden><dt>Cada paga extra (neta)</dt><dd id="extra">–</dd></div>', "Calcular IRPF")
   + '<p class="note" id="low" hidden>Con este salario, en la declaración de la renta puedes aplicar la deducción por rendimientos del trabajo de hasta <strong id="low-amount"></strong>, si cumples los requisitos. No está descontada en la nómina.</p>'
   + '<p class="note">Estimación para territorio común (no incluye País Vasco, Navarra, Ceuta ni Melilla, ni discapacidad, ascendientes, pensiones compensatorias o cotización de solidaridad).</p>',
 body='''
<h2>Cómo se hace el cálculo del IRPF 2026 en la nómina</h2>
<p>Tu empresa no aplica un único porcentaje fijo. Sigue el algoritmo de retenciones de la Agencia Tributaria:</p>
<ol>
<li>Resta las cotizaciones del trabajador a la Seguridad Social: <strong>6,50 %</strong> en contratos indefinidos (4,70 % contingencias comunes, 1,55 % desempleo, 0,10 % formación y 0,15 % MEI) y 6,55 % en temporales, con una base máxima de 5.101,20 € al mes.</li>
<li>Descuenta 2.000 € de otros gastos y, en sueldos bajos, la reducción por rendimientos del trabajo (hasta 7.302 €).</li>
<li>Aplica la escala de retención a esa base y resta la misma escala aplicada a tu mínimo personal y familiar (5.550 € como punto de partida).</li>
<li>Comprueba los límites: por debajo de cierto salario no se retiene y, hasta 35.200 €, la cuota no puede superar el 43 % de lo que excede ese límite.</li>
<li>Divide la cuota entre tu salario bruto: ese es tu tipo de retención.</li>
</ol>
<h2>Escala de retención del IRPF 2026</h2>
''' + table(["Base de retención", "Tipo"], [["Hasta 12.450 €", "19 %"], ["12.450 – 20.200 €", "24 %"], ["20.200 – 35.200 €", "30 %"], ["35.200 – 60.000 €", "37 %"], ["60.000 – 300.000 €", "45 %"], ["Más de 300.000 €", "47 %"]]) + '''
<p>El sistema es progresivo: cada tipo se aplica solo a la parte de la base que cae en su tramo. Subir de tramo nunca hace que cobres menos en total por el simple cambio de tipo marginal.</p>
<h2>Retención y sueldo neto según salario bruto</h2>
<p>Ejemplos para una persona soltera, menor de 65 años, sin hijos, con contrato indefinido y 12 pagas.</p>
''' + table(["Bruto anual", "Retención", "IRPF anual", "Neto mensual"], [[a+" €", b+" %", c+" €", d+" €"] for a,b,c,d in salaries]) + '''
<h2>Retención no es lo mismo que declaración de la renta</h2>
<p>La retención es un adelanto. En la declaración se calcula el impuesto definitivo con la escala estatal (del 9,5 % al 24,5 %) más la de tu comunidad autónoma y tus deducciones. Por eso puede salirte a pagar o a devolver.</p>
<p>En 2026 existe además una deducción de hasta 590,89 € para rendimientos del trabajo de hasta 17.094 € brutos (el salario mínimo), que se reduce poco a poco y desaparece en 20.048,45 €.</p>
<p>Si con tu sueldo neto estás valorando una vivienda, compara en la calculadora de <a href="{url:alquiler}">alquilar o comprar</a> o estima la cuota en la <a href="{url:prestamos}">calculadora de préstamos</a>.</p>
''',
 faqs=[
  ("¿Cuánto IRPF me quitan en 2026 con 25.000 € brutos?", "Para una persona soltera sin hijos y contrato indefinido, la retención ronda el 14,09 %, unos 3.522,50 € al año. La situación familiar puede reducirla."),
  ("¿Desde qué sueldo se retiene IRPF en 2026?", "Depende de la situación familiar. Para el caso general sin hijos, no hay retención hasta 15.876 € brutos anuales; con cónyuge sin rentas o hijos el límite es mayor."),
  ("¿Cobrar en 14 pagas cambia el IRPF?", "No cambia el total anual ni el porcentaje de retención. Solo reparte el salario de otra forma: pagas ordinarias más pequeñas y dos extras."),
  ("¿Puedo pedir que me retengan más?", "Sí. Puedes solicitar a tu empresa un tipo de retención superior para evitar que la declaración te salga a pagar."),
  ("¿Por qué mi nómina no coincide exactamente?", "La empresa puede tener en cuenta retribución variable, especie, discapacidad, ascendientes, hipoteca anterior a 2013 o regularizaciones a lo largo del año."),
  ("¿Los autónomos usan este cálculo?", "No. Los autónomos aplican retenciones fijas en factura (con carácter general el 15 %, o el 7 % en los primeros años) o pagos fraccionados."),
 ],
 related=[("iva", "Calcular IVA online"), ("iva2", "Liquidación del impuesto al valor agregado"), ("alquiler", "Rent vs buy: alquilar o comprar")],
 sources=[("AEAT: algoritmo de retenciones 2026", "https://sede.agenciatributaria.gob.es/static_files/Sede/Programas_ayuda/Retenciones/2026/ALGORITMO_2026.pdf"),
          ("Agencia Tributaria: IRPF", "https://sede.agenciatributaria.gob.es/Sede/irpf.html")],
)
