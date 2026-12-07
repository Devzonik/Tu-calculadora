from .helpers import *

inputs = (field("stake", "Importe apostado", "10", "€")
  + select("format", "Formato de cuota", [("decimal", "Decimal (2,50)"), ("fraccional", "Fraccional (3/2)"), ("americana", "Americana (+150)")])
  + '<div id="legs" class="legs"></div><div class="legs-actions"><button type="button" id="add" data-recalc class="btn-ghost">Añadir selección</button><button type="button" id="remove" data-recalc class="btn-ghost">Quitar última</button></div>')

margin_tool = ('<h2>Calculadora del margen de la casa</h2><p>Escribe las cuotas decimales de todos los resultados de un mismo mercado. Deja vacía la «X» si no hay empate.</p>'
  '<form id="margin-form" class="mini" novalidate>' + field("m1", "Cuota 1", "1,91") + field("mx", "Cuota X", "") + field("m2", "Cuota 2", "1,91")
  + '<p class="mini-out">Margen de la casa: <output id="margin">–</output></p></form>')

PAGE = dict(
 key="apuestas", slug="calculadora-apuestas", name="Apuestas (bet calculator)", symbol="×", category="finanzas",
 keyword="bet calculator betmentor", js="apuestas", ads=False, adult=True,
 title="Bet Calculator: calculadora de apuestas y BetMentor",
 description="Bet calculator independiente (¿buscabas BetMentor?): calcula ganancias de apuestas simples y combinadas, convierte cuotas y mide el margen. +18.",
 h1="Bet calculator: calculadora de apuestas simples y combinadas",
 lead="Calcula el retorno, el beneficio y la probabilidad implícita antes de decidir nada. Solo para mayores de 18 años.",
 card="Retorno, probabilidad implícita y margen. +18.",
 calc=calc(inputs, "Retorno total si aciertas", row("Tipo", "type") + row("Beneficio neto", "profit") + row("Cuota total (decimal)", "odds") + row("Probabilidad implícita", "prob"), "Calcular apuesta")
   + '<p class="note warn">+18. Jugar puede causar adicción. Esta página no acepta apuestas ni recomienda casas de apuestas. Si el juego te está afectando, llama gratis a FEJAR: <a href="tel:900200225">900 200 225</a>.</p>',
 body='''
<p class="note">Tu Calculadora es una herramienta independiente. No está afiliada, patrocinada ni aprobada por BetMentor ni por ningún operador de juego. Si buscabas una «bet calculator BetMentor», aquí puedes hacer los cálculos básicos sin registrarte.</p>
<h2>Cómo se calculan las ganancias de una apuesta</h2>
<p class="formula">Retorno = importe × cuota · Beneficio = retorno − importe</p>
<p>En una combinada, las cuotas se multiplican entre sí. Con 10 € en dos selecciones a 1,80 y 2,00, la cuota total es 3,60 y el retorno 36 €. Para cobrar tienes que acertar <strong>las dos</strong>.</p>
<h2>Formatos de cuota y probabilidad implícita</h2>
''' + table(["Decimal", "Fraccional", "Americana", "Probabilidad implícita"], [["1,50", "1/2", "-200", "66,7 %"], ["2,00", "1/1", "+100", "50 %"], ["2,50", "3/2", "+150", "40 %"], ["4,00", "3/1", "+300", "25 %"], ["10,00", "9/1", "+900", "10 %"]]) + '''
<p>La probabilidad implícita es 100 ÷ cuota decimal. No es la probabilidad real del suceso: incluye el margen del operador.</p>
''' + margin_tool + '''
<h2>Por qué las combinadas son más arriesgadas</h2>
<p>El margen se acumula con cada selección. Si cada suceso tiene un 50 % real de probabilidad y la cuota es 1,91, en una apuesta simple pierdes de media un 4,5 % de lo apostado; en una combinada de tres, cerca del 13 %. El premio grande llega muy pocas veces.</p>
<h2>Juego responsable</h2>
<ul>
<li>Apostar no es una forma de ganar dinero ni de recuperar pérdidas.</li>
<li>Fija antes un límite de dinero y de tiempo, y respétalo.</li>
<li>En España puedes inscribirte en el registro de autoprohibición (RGIAJ) de la Dirección General de Ordenación del Juego.</li>
<li>FEJAR atiende gratis en el 900 200 225.</li>
</ul>
<p>Si quieres calcular dinero que sí puedes planificar, prueba el <a href="{url:prestamos}">simulador de préstamos</a> o el <a href="{url:irpf}">cálculo de sueldo neto 2026</a>.</p>
''',
 faqs=[
  ("¿Es esta la calculadora oficial de BetMentor?", "No. Es una herramienta independiente de Tu Calculadora, sin relación con BetMentor ni con ningún operador."),
  ("¿Cómo se calcula una apuesta combinada?", "Multiplica las cuotas decimales de todas las selecciones y el resultado por el importe apostado."),
  ("¿Qué es la probabilidad implícita?", "Es la probabilidad que refleja una cuota: 100 dividido entre la cuota decimal."),
  ("¿Qué es el margen de la casa?", "Es el exceso sobre el 100 % al sumar las probabilidades implícitas de todos los resultados. Es la ventaja del operador."),
  ("¿Esta calculadora predice resultados?", "No. Solo hace operaciones matemáticas; no ofrece pronósticos ni consejos de apuesta."),
 ],
 related=[("prestamos", "Loan calculator"), ("irpf", "Cálculo IRPF 2026"), ("iva", "Calcular IVA")],
 sources=[("DGOJ: Jugar Bien", "https://www.jugarbien.es/"), ("FEJAR", "https://fejar.org/")],
)
