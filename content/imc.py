from .helpers import *

inputs = field("weight", "Peso", "70", "kg") + field("height", "Altura", "175", "cm")
ranges = [[f"{cm} cm", f"{es(18.5*(cm/100)**2,1)} – {es(24.9*(cm/100)**2,1)} kg"] for cm in range(150, 196, 5)]
bar = ('<div class="bar" aria-hidden="true"><i style="flex:3.5;background:#8ecae6"></i><i style="flex:6.5;background:#74c69d"></i>'
       '<i style="flex:5;background:#ffd166"></i><i style="flex:10;background:#ef8a62"></i><b id="marker"></b></div>')

PAGE = dict(
 key="imc", slug="calcular-imc", name="Calcular IMC", symbol="kg", category="salud",
 keyword="imc calcular", js="imc",
 title="IMC calcular: calculadora de índice de masa corporal",
 description="IMC calcular al instante: introduce peso y altura y conoce tu índice de masa corporal, su categoría según la OMS y tu rango de peso saludable.",
 h1="IMC: calcular tu índice de masa corporal",
 lead="Escribe tu peso y tu altura para ver tu IMC, la categoría de la OMS y el rango de peso orientativo.",
 card="Índice de masa corporal y rango de peso.",
 calc=calc(inputs, "Tu IMC", row("Categoría (adultos, OMS)", "category") + row("Peso orientativo para tu altura", "range"), "Calcular IMC", bar)
   + '<p class="note">Resultado informativo para personas adultas. No es un diagnóstico médico.</p>',
 body='''
<h2>Cómo se calcula el IMC</h2>
<p class="formula">IMC = peso (kg) ÷ altura (m)²</p>
<p>Una persona de 70 kg y 1,75 m tiene un IMC de 70 ÷ (1,75 × 1,75) = <strong>22,9</strong>.</p>
<h2>Tabla de IMC para adultos según la OMS</h2>
''' + table(["IMC", "Categoría"], [["Menos de 18,5", "Bajo peso"], ["18,5 – 24,9", "Peso normal"], ["25 – 29,9", "Sobrepeso"], ["30 – 34,9", "Obesidad grado I"], ["35 – 39,9", "Obesidad grado II"], ["40 o más", "Obesidad grado III"]]) + '''
<h2>Peso correspondiente a un IMC normal según la altura</h2>
''' + table(["Altura", "Peso con IMC 18,5 – 24,9"], ranges) + '''
<h2>Qué no dice el IMC</h2>
<p>El IMC es una medida de cribado: relaciona peso y altura, pero no distingue entre músculo y grasa ni indica dónde se acumula la grasa. Puede clasificar mal a deportistas con mucha masa muscular, a personas mayores y a algunas poblaciones.</p>
<ul>
<li><strong>Niños y adolescentes:</strong> se interpreta con percentiles por edad y sexo, no con esta tabla.</li>
<li><strong>Embarazo y lactancia:</strong> el IMC actual no es una referencia válida.</li>
<li><strong>Perímetro de cintura:</strong> aporta información complementaria sobre la grasa abdominal.</li>
</ul>
<p>Si tu resultado queda fuera del rango normal o te preocupa tu salud, consulta con tu médico o con un dietista-nutricionista, que podrá valorar tu caso completo.</p>
<p>¿Buscas otra medida? Prueba la <a href="{url:volumen}">calculadora de volumen</a> o consulta todas las herramientas en la <a href="/">página principal de Tu Calculadora</a>.</p>
''',
 faqs=[
  ("¿Cuál es el IMC normal?", "Para adultos, la OMS considera peso normal un IMC entre 18,5 y 24,9."),
  ("¿El IMC es igual para hombres y mujeres?", "La fórmula y los puntos de corte en adultos son los mismos, aunque la proporción de grasa corporal suele diferir."),
  ("¿Puedo usar el IMC si hago musculación?", "Con cautela. Un IMC alto puede deberse a masa muscular y no a exceso de grasa."),
  ("¿Sirve para niños?", "No directamente. En menores se usan tablas de percentiles por edad y sexo que interpreta el pediatra."),
  ("¿Se guardan mi peso y mi altura?", "No. El cálculo se hace en tu navegador y no enviamos esos datos a ningún servidor."),
 ],
 related=[("volumen", "Calculadora de volumen"), ("irpf", "Cálculo IRPF 2026"), ("iva", "Calcular IVA")],
 sources=[("OMS: obesidad y sobrepeso", "https://www.who.int/es/news-room/fact-sheets/detail/obesity-and-overweight")],
)
