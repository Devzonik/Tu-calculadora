from .helpers import *

def group(prefix, legend, defaults):
    return (f'<fieldset class="group"><legend>{legend}</legend>'
            + "".join(field(f"{prefix}{r}", f"Base al {r} %", defaults[i], "€") for i, r in enumerate((21, 10, 4)))
            + '</fieldset>')

inputs = (group("s", "Ventas (IVA repercutido)", ("10000", "0", "0"))
          + group("p", "Compras y gastos deducibles (IVA soportado)", ("4000", "0", "0"))
          + field("prev", "Cuota a compensar de periodos anteriores", "0", "€"))

PAGE = dict(
 key="iva2", slug="calculo-impuesto-valor-agregado", name="Impuesto al valor agregado", symbol="±", category="impuestos",
 keyword="calculo del impuesto al valor agregado", js="iva-liquidacion",
 title="Cálculo del impuesto al valor agregado a pagar",
 description="Cálculo del impuesto al valor agregado: resta el IVA soportado al IVA repercutido y descubre cuánto debes ingresar o compensar en tu liquidación.",
 h1="Cálculo del impuesto al valor agregado a pagar",
 lead="Introduce tus ventas y compras sin IVA para saber si tu liquidación sale a ingresar o a compensar.",
 card="Liquidación: IVA repercutido menos IVA soportado.",
 calc=calc(inputs, "IVA a ingresar", row("IVA repercutido (ventas)", "out") + row("IVA soportado (compras)", "inp") + row("Compensación anterior", "prv"), "Calcular liquidación"),
 body='''
<h2>Qué es el impuesto al valor agregado</h2>
<p>El impuesto al valor agregado, llamado en España Impuesto sobre el Valor Añadido, grava el consumo en cada fase de producción y venta. Cada empresa solo aporta la parte que corresponde al valor que ella añade: cobra IVA a sus clientes y descuenta el que ha pagado a sus proveedores.</p>
<h2>Fórmula de la liquidación</h2>
<p class="formula">IVA a pagar = IVA repercutido − IVA soportado deducible − cuotas a compensar</p>
<ul>
<li><strong>IVA repercutido:</strong> el que añades en tus facturas de venta.</li>
<li><strong>IVA soportado deducible:</strong> el de compras y gastos relacionados con tu actividad y justificados con factura.</li>
<li><strong>Cuotas a compensar:</strong> saldo a tu favor de liquidaciones anteriores.</li>
</ul>
<h3>Ejemplo de un trimestre</h3>
<p>Facturas 10.000 € al 21 % (repercutes 2.100 €) y compras 4.000 € al 21 % (soportas 840 €). Debes ingresar 2.100 − 840 = <strong>1.260 €</strong>.</p>
<h2>Ejemplo de la cadena de valor</h2>
''' + table(["Fase", "Venta sin IVA", "IVA cobrado (21 %)", "IVA pagado antes", "Ingresa en Hacienda"], [
   ["Fabricante de materia prima", "100 €", "21 €", "0 €", "21 €"],
   ["Taller", "250 €", "52,50 €", "21 €", "31,50 €"],
   ["Tienda", "400 €", "84 €", "52,50 €", "31,50 €"]]) + '''
<p>La suma ingresada es 84 €, exactamente el 21 % del precio final sin impuestos (400 €). Quien soporta el impuesto es el consumidor.</p>
<h2>Plazos del modelo 303 en España</h2>
''' + table(["Trimestre", "Meses", "Plazo general de presentación"], [
   ["1.º", "Enero a marzo", "1 al 20 de abril"], ["2.º", "Abril a junio", "1 al 20 de julio"],
   ["3.º", "Julio a septiembre", "1 al 20 de octubre"], ["4.º", "Octubre a diciembre", "1 al 30 de enero"]]) + '''
<p>Si el último día es inhábil, el plazo pasa al siguiente día hábil. Las grandes empresas y quienes están en el registro de devolución mensual presentan cada mes.</p>
<h2>Tipos generales en países de habla hispana</h2>
''' + table(["País", "Impuesto", "Tipo general"], [
   ["España", "IVA", "21 %"], ["México", "IVA", "16 %"], ["Argentina", "IVA", "21 %"], ["Colombia", "IVA", "19 %"],
   ["Chile", "IVA", "19 %"], ["Perú", "IGV", "18 %"], ["Ecuador", "IVA", "15 %"], ["Uruguay", "IVA", "22 %"]]) + '''
<p>Los plazos, deducciones y tipos reducidos cambian en cada país. Si solo necesitas sumar o restar el impuesto a un precio, usa la herramienta para <a href="{url:iva}">calcular IVA</a>.</p>
''',
 faqs=[
  ("¿Qué pasa si el IVA soportado es mayor que el repercutido?", "La liquidación sale negativa. Puedes compensar ese saldo en periodos siguientes y, en la última liquidación del año, solicitar la devolución."),
  ("¿Todo el IVA de mis gastos es deducible?", "No. Debe estar vinculado a tu actividad, documentado con factura completa y no estar excluido por la ley. Algunos gastos, como los de un vehículo de uso mixto, solo se deducen en parte."),
  ("¿Cuál es la diferencia entre IVA repercutido y soportado?", "El repercutido es el que cobras a tus clientes; el soportado es el que pagas a tus proveedores."),
  ("¿Es lo mismo impuesto al valor agregado que IVA?", "Sí. «Impuesto al Valor Agregado» es la denominación habitual en Latinoamérica e «Impuesto sobre el Valor Añadido» la que se usa en España."),
  ("¿Los recargos de equivalencia se incluyen aquí?", "No. Los comerciantes minoristas en recargo de equivalencia siguen un régimen especial y normalmente no presentan el modelo 303 por esa actividad."),
  ("¿Este resultado sirve como declaración oficial?", "No. Es una estimación para planificar tu tesorería. La declaración se presenta en la sede electrónica de tu administración tributaria."),
 ],
 related=[("iva", "Calcular IVA de un precio"), ("irpf", "Cálculo del IRPF 2026"), ("prestamos", "Calculadora de préstamos")],
 sources=[("Agencia Tributaria: modelo 303", "https://sede.agenciatributaria.gob.es/Sede/iva.html")],
)
