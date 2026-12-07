from .helpers import *

inputs = ('<fieldset class="seg"><legend>Qué quieres hacer</legend>'
  '<label><input type="radio" name="mode" value="add" checked><span>Añadir IVA</span></label>'
  '<label><input type="radio" name="mode" value="remove"><span>Quitar IVA</span></label></fieldset>'
  + field("amount", "Importe", "100", "€")
  + select("rate", "Tipo de IVA", [("21", "21 % general"), ("10", "10 % reducido"), ("4", "4 % superreducido"), ("otro", "Otro porcentaje")])
  + '<div id="custom-wrap" hidden>' + field("custom", "Porcentaje de IVA", "16", "%").replace(' id="custom-wrap"', '') + '</div>')

examples = [[f"{es(v,0)} €", f"{es(v*1.21)} €", f"{es(v*1.10)} €", f"{es(v*1.04)} €"] for v in (10, 50, 100, 250, 500, 1000, 3000)]

PAGE = dict(
 key="iva", slug="calcular-iva", name="Calcular IVA", symbol="%", category="impuestos",
 keyword="calcular iva", js="iva",
 title="Calcular IVA online: añadir o quitar 21%, 10% y 4%",
 description="Calcular IVA es fácil: añade o quita el 21 %, 10 % o 4 % a cualquier importe y obtén base imponible, cuota y total al instante. Gratis y sin registro.",
 h1="Calcular IVA: añadir o quitar el IVA de un precio",
 lead="Escribe el importe, elige el tipo y verás al momento la base imponible, la cuota de IVA y el total.",
 card="Añade o quita el 21 %, 10 % o 4 % a cualquier precio.",
 calc=calc(inputs, "Precio con IVA", row("Base imponible", "net") + row("IVA", "vat", "vat-label") + row("Total", "total")),
 body='''
<h2>Cómo calcular el IVA paso a paso</h2>
<p>El IVA (Impuesto sobre el Valor Añadido) es un porcentaje que se suma al precio de venta de bienes y servicios. Hay dos operaciones habituales y cada una tiene su fórmula.</p>
<h3>Añadir el IVA a un precio sin impuestos</h3>
<p class="formula">Total = base imponible × (1 + tipo ÷ 100)</p>
<p>Con una base de 200 € al 21 %: la cuota es 200 × 0,21 = <strong>42 €</strong> y el total, <strong>242 €</strong>.</p>
<h3>Quitar el IVA a un precio que ya lo incluye</h3>
<p class="formula">Base imponible = total ÷ (1 + tipo ÷ 100)</p>
<p>Si pagas 121 € con IVA del 21 %, la base es 121 ÷ 1,21 = <strong>100 €</strong> y la cuota, 21 €. El error más común es restar el 21 % al total: 121 − 21 % da 95,59 €, y es incorrecto porque el porcentaje se aplicó sobre la base, no sobre el total.</p>
<h2>Tipos de IVA en España en 2026</h2>
''' + table(["Tipo", "Porcentaje", "Ejemplos habituales"], [
   ["General", "21 %", "Ropa, electrónica, muebles, servicios profesionales, electricidad"],
   ["Reducido", "10 %", "Muchos alimentos, hostelería, transporte de viajeros, vivienda nueva"],
   ["Superreducido", "4 %", "Pan, leche, huevos, frutas y verduras, libros, medicamentos de uso humano"]]) + '''
<p>La lista completa y sus excepciones las publica la Agencia Tributaria. Canarias no aplica IVA sino el IGIC, y Ceuta y Melilla aplican el IPSI. En 2026 hubo rebajas temporales en energía y carburantes; comprueba el tipo vigente en la fecha de tu factura.</p>
<h2>Tabla rápida: precios con IVA incluido</h2>
''' + table(["Base", "Con 21 %", "Con 10 %", "Con 4 %"], examples) + '''
<h2>IVA, factura y declaración trimestral</h2>
<p>En una factura deben aparecer por separado la base imponible, el tipo aplicado y la cuota. Si eres autónomo o empresa, no ingresas en Hacienda todo el IVA que cobras: puedes restar el que has pagado en tus gastos deducibles. Para esa operación usa la <a href="{url:iva2}">calculadora del impuesto al valor agregado a pagar</a>.</p>
<p>Si además trabajas por cuenta ajena, quizá te interese el <a href="{url:irpf}">cálculo del IRPF 2026</a> para saber cuánto te retienen en la nómina.</p>
''',
 faqs=[
  ("¿Cómo se calcula el 21 % de IVA?", "Multiplica la base por 0,21 para obtener la cuota, o por 1,21 para obtener directamente el precio con IVA. Con 50 €, la cuota es 10,50 € y el total 60,50 €."),
  ("¿Cómo saco el IVA de un total?", "Divide el total entre 1,21 (si el tipo es del 21 %), 1,10 (10 %) o 1,04 (4 %). El resultado es la base imponible y la diferencia con el total es el IVA."),
  ("¿Qué diferencia hay entre base imponible y total?", "La base imponible es el precio antes de impuestos. El total es la base más la cuota de IVA, es decir, lo que paga el cliente."),
  ("¿Qué IVA lleva la compra de una vivienda?", "La vivienda nueva tributa al 10 % de IVA en general. La de segunda mano no lleva IVA, sino el Impuesto de Transmisiones Patrimoniales (ITP), que fija cada comunidad."),
  ("¿Puedo calcular el IVA de otros países?", "Sí. Elige «Otro porcentaje» y escribe el tipo, por ejemplo 16 en México, 19 en Chile y Colombia o 18 de IGV en Perú."),
  ("¿Esta calculadora guarda mis importes?", "No. El cálculo se hace en tu navegador y las cifras que escribes no se envían a ningún servidor."),
 ],
 related=[("iva2", "Calcular el IVA a ingresar en Hacienda"), ("irpf", "Cálculo del IRPF 2026 y sueldo neto"), ("prestamos", "Calcular la cuota de un préstamo")],
 sources=[("Agencia Tributaria: IVA", "https://sede.agenciatributaria.gob.es/Sede/iva.html")],
)
