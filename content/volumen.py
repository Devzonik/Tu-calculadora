from .helpers import *

inputs = (select("shape", "Figura", [("ortoedro", "Prisma rectangular (caja, piscina, habitación)"), ("cubo", "Cubo"), ("cilindro", "Cilindro (depósito, tubo)"), ("esfera", "Esfera"), ("cono", "Cono"), ("piramide", "Pirámide de base rectangular")])
  + select("unit", "Unidad de las medidas", [("mm", "Milímetros"), ("cm", "Centímetros"), ("m", "Metros"), ("in", "Pulgadas"), ("ft", "Pies")], "cm")
  + field("d0", "Largo", "50") + field("d1", "Ancho", "40") + field("d2", "Alto", "30"))

PAGE = dict(
 key="volumen", slug="calculadora-volumen", name="Volumen (volume calculator)", symbol="m³", category="matematicas",
 keyword="volume calculator", js="volumen",
 title="Volume Calculator: calculadora de volumen y litros",
 description="Volume calculator en español: calcula el volumen de cajas, cubos, cilindros, esferas, conos y pirámides y conviértelo a litros y metros cúbicos.",
 h1="Volume calculator: calculadora de volumen",
 lead="Elige la figura, escribe sus medidas y obtén el volumen en litros, metros cúbicos y más.",
 card="Volumen de 6 figuras, en litros y m³.",
 calc=calc(inputs, "Volumen en litros", row("Metros cúbicos", "m3") + row("Centímetros cúbicos", "cm3") + row("En la unidad elegida", "own") + row("Galones", "gal"), "Calcular volumen"),
 body='''
<h2>Fórmulas de volumen</h2>
''' + table(["Figura", "Fórmula", "Datos necesarios"], [
   ["Cubo", "V = a³", "Lado a"], ["Prisma rectangular", "V = largo × ancho × alto", "Tres medidas"],
   ["Cilindro", "V = π × r² × h", "Radio y altura"], ["Esfera", "V = 4/3 × π × r³", "Radio"],
   ["Cono", "V = π × r² × h ÷ 3", "Radio y altura"], ["Pirámide rectangular", "V = largo × ancho × h ÷ 3", "Base y altura"]]) + '''
<p>Si conoces el diámetro en lugar del radio, divídelo entre dos antes de escribirlo.</p>
<h2>Equivalencias entre unidades de volumen</h2>
''' + table(["Unidad", "Equivale a"], [["1 m³", "1.000 litros"], ["1 litro", "1.000 cm³"], ["1 cm³", "1 mililitro"], ["1 ft³", "28,317 litros"], ["1 galón (EE. UU.)", "3,785 litros"]]) + '''
<h2>Ejemplos prácticos</h2>
<h3>Cuánta agua cabe en una piscina</h3>
<p>Una piscina rectangular de 8 m × 4 m con 1,5 m de profundidad media tiene 8 × 4 × 1,5 = <strong>48 m³</strong>, es decir, 48.000 litros.</p>
<h3>Capacidad de un depósito cilíndrico</h3>
<p>Con 50 cm de radio y 120 cm de altura: π × 50² × 120 ≈ 942.478 cm³, unos <strong>942 litros</strong>.</p>
<h3>Volumen para una mudanza o un envío</h3>
<p>Una caja de 60 × 40 × 40 cm ocupa 0,096 m³. Multiplica por el número de cajas para estimar el espacio total.</p>
<p>Para presupuestar materiales con impuestos, puedes <a href="{url:iva}">calcular el IVA</a> del importe. Si planeas mudarte, compara antes <a href="{url:alquiler}">alquilar o comprar</a>.</p>
''',
 faqs=[
  ("¿Cómo paso de metros cúbicos a litros?", "Multiplica los metros cúbicos por 1.000. Por ejemplo, 2,5 m³ son 2.500 litros."),
  ("¿Cómo calculo el volumen de una habitación?", "Multiplica largo por ancho por altura. Una habitación de 4 × 3 × 2,5 m tiene 30 m³."),
  ("¿Qué diferencia hay entre volumen y capacidad?", "El volumen es el espacio que ocupa un cuerpo; la capacidad es lo que cabe dentro de un recipiente. En depósitos usa las medidas interiores."),
  ("¿Puedo usar medidas en pulgadas o pies?", "Sí. Elige la unidad y la calculadora convierte el resultado a litros y metros cúbicos."),
  ("¿Cómo calculo una piscina con fondo inclinado?", "Usa la profundidad media: suma la mínima y la máxima y divide entre dos, si la pendiente es uniforme."),
 ],
 related=[("imc", "Calcular IMC"), ("iva", "Calcular IVA de materiales"), ("alquiler", "Rent vs buy calculator")],
 sources=[],
)
