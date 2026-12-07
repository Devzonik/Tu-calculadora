"""Páginas de categoría, información y legales."""

HUBS = [
 dict(slug="impuestos", name="Impuestos", pages=["irpf", "iva", "iva2"],
  title="Calculadoras de impuestos: IVA e IRPF 2026",
  description="Calculadoras de impuestos gratis: cálculo del IRPF 2026, calcular IVA y liquidación del impuesto al valor agregado, con fórmulas y ejemplos.",
  h1="Calculadoras de impuestos",
  lead="IRPF de la nómina e IVA, con las cifras de 2026 y la fórmula a la vista.",
  body='''<h2>Qué calculadora de impuestos necesitas</h2>
<ul>
<li>Para saber cuánto cobrarás limpio, usa el <a href="{url:irpf}">cálculo del IRPF 2026</a>.</li>
<li>Para sumar o quitar el impuesto a un precio o una factura, usa <a href="{url:iva}">calcular IVA</a>.</li>
<li>Para saber cuánto ingresar en tu declaración como autónomo o empresa, usa el <a href="{url:iva2}">cálculo del impuesto al valor agregado</a>.</li>
</ul>
<h2>IRPF e IVA: en qué se diferencian</h2>
<p>El IRPF es un impuesto directo y progresivo sobre tu renta: cuanto más ganas, mayor es el porcentaje que se aplica a los últimos tramos. El IVA es un impuesto indirecto sobre el consumo: el tipo depende del producto o servicio, no de quién compra.</p>
<p>Las cifras corresponden a España salvo que la página indique otra cosa. Revisa en cada calculadora las fuentes oficiales y las limitaciones.</p>'''),
 dict(slug="finanzas", name="Finanzas", pages=["prestamos", "alquiler", "apuestas"],
  title="Calculadoras financieras: préstamos y vivienda",
  description="Calculadoras financieras gratis en español: loan calculator para préstamos, rent vs buy calculator para vivienda y bet calculator de cuotas.",
  h1="Calculadoras financieras",
  lead="Préstamos, vivienda y probabilidades: números claros antes de decidir.",
  body='''<h2>Decisiones de dinero, paso a paso</h2>
<p>Empieza por lo que ingresas con el <a href="{url:irpf}">cálculo de sueldo neto e IRPF 2026</a>. Con esa cifra, la <a href="{url:prestamos}">calculadora de préstamos</a> te dice qué cuota supone una deuda y cuánto cuesta en total.</p>
<p>Si la decisión es sobre vivienda, la herramienta para <a href="{url:alquiler}">alquilar o comprar</a> compara el patrimonio final de ambas opciones, no solo la mensualidad.</p>
<p>La <a href="{url:apuestas}">calculadora de apuestas</a> (+18) muestra la probabilidad implícita y el margen de una cuota. Apostar no es una forma de inversión.</p>'''),
]

HOME_FAQ = [
 ("¿Tu Calculadora es gratis?", "Sí. Todas las calculadoras se usan sin pagar y sin crear una cuenta."),
 ("¿Se guardan los datos que escribo?", "No. Las operaciones se hacen en tu navegador y las cifras de los formularios no se envían a nuestro servidor."),
 ("¿Funcionan en el móvil?", "Sí. Las páginas se adaptan a móviles, tabletas y ordenadores."),
 ("¿Puedo usar los resultados como asesoramiento?", "No. Son estimaciones informativas. Para decisiones fiscales, financieras o de salud consulta a un profesional."),
]

def info_pages(cfg):
    owner = cfg["owner"] or "[pendiente: nombre del titular]"
    email = cfg["email"]
    mail = f'<a href="mailto:{email}">{email}</a>' if email else "[pendiente: correo de contacto]"
    site = cfg["site_url"] or "este sitio web"
    nif = f"<li>NIF: {cfg['owner_id']}</li>" if cfg["owner_id"] else ""
    addr = f"<li>Domicilio: {cfg['owner_address']}</li>" if cfg["owner_address"] else ""
    return [
 dict(slug="sobre-nosotros", name="Sobre nosotros", title="Sobre nosotros | Tu Calculadora",
  description="Qué es Tu Calculadora, quién mantiene el sitio y cómo trabajamos para ofrecer calculadoras claras, gratuitas y revisadas en español.",
  body=f'''<p>Tu Calculadora es un sitio de calculadoras gratuitas en español sobre impuestos, finanzas, salud y matemáticas. Lo mantiene {owner}, desarrollador web.</p>
<h2>Qué intentamos hacer</h2>
<p>Que obtengas un resultado en pocos segundos y entiendas de dónde sale. Por eso cada calculadora explica su fórmula, muestra ejemplos, indica sus limitaciones y enlaza a la fuente cuando depende de una norma.</p>
<h2>Cómo escribirnos</h2>
<p>Si encuentras un error o echas en falta una herramienta, ve a la página de <a href="/contacto/">contacto</a>. Consulta también nuestra <a href="/metodologia/">metodología</a>.</p>'''),
 dict(slug="metodologia", name="Metodología y fuentes", title="Metodología y fuentes | Tu Calculadora",
  description="Cómo se construyen y revisan las calculadoras de Tu Calculadora: fórmulas, fuentes oficiales, pruebas, actualizaciones y corrección de errores.",
  body='''<h2>Fórmulas y fuentes</h2>
<p>Las calculadoras matemáticas usan fórmulas estándar. Las que dependen de normas toman sus cifras de organismos como la Agencia Tributaria, el BOE o la Organización Mundial de la Salud, y enlazan la referencia en la propia página.</p>
<h2>Pruebas</h2>
<p>Las funciones de cálculo se comprueban con casos de resultado conocido antes de publicar cambios.</p>
<h2>Actualizaciones y errores</h2>
<p>Cada calculadora indica la fecha de su última actualización. Cuando cambia una norma revisamos las cifras. Si detectas un error, avísanos desde la página de <a href="/contacto/">contacto</a>.</p>
<h2>Publicidad e independencia</h2>
<p>El sitio puede financiarse con publicidad. Los anuncios no modifican los resultados de las calculadoras.</p>'''),
 dict(slug="contacto", name="Contacto", title="Contacto | Tu Calculadora",
  description="Contacta con Tu Calculadora para avisar de un error, proponer una nueva calculadora o consultar sobre privacidad y publicidad.",
  body=f'''<p>Escríbenos a {mail}.</p>
<h2>Para ayudarte antes</h2>
<ul><li>Indica la calculadora y la dirección de la página.</li><li>Copia los datos que introdujiste y el resultado que esperabas.</li></ul>
<p>No envíes documentos ni datos personales sensibles. No ofrecemos asesoramiento fiscal, financiero ni médico individual.</p>'''),
 dict(slug="aviso-legal", name="Aviso legal", title="Aviso legal | Tu Calculadora",
  description="Aviso legal de Tu Calculadora: titular del sitio web, condiciones de uso de los contenidos y responsabilidad sobre los resultados.",
  body=f'''<h2>Titular del sitio</h2>
<ul><li>Titular: {owner}</li>{nif}{addr}<li>Correo: {mail}</li><li>Sitio web: {site}</li></ul>
<h2>Propiedad intelectual</h2>
<p>Los textos, el diseño y el código del sitio pertenecen a su titular o se usan con autorización. Las marcas de terceros citadas pertenecen a sus propietarios y su mención no implica relación alguna.</p>
<h2>Responsabilidad</h2>
<p>Los resultados son orientativos. El titular no responde de decisiones tomadas solo a partir de ellos ni del contenido de sitios externos enlazados.</p>'''),
 dict(slug="politica-de-privacidad", name="Política de privacidad", title="Política de privacidad | Tu Calculadora",
  description="Política de privacidad de Tu Calculadora: qué datos se tratan, publicidad de Google, cookies, tus derechos y cómo ejercerlos.",
  body=f'''<h2>Responsable</h2><p>{owner}. Contacto: {mail}.</p>
<h2>Datos de las calculadoras</h2>
<p>Las cifras que introduces se procesan en tu navegador. No se envían ni se almacenan en nuestro servidor.</p>
<h2>Datos técnicos</h2>
<p>El proveedor de alojamiento puede registrar datos como la dirección IP, el navegador y la fecha de acceso para la seguridad y el funcionamiento del sitio (interés legítimo).</p>
<h2>Publicidad de Google</h2>
<p>Este sitio puede mostrar anuncios de Google AdSense. Proveedores externos, incluido Google, utilizan cookies para mostrar anuncios basados en las visitas anteriores del usuario a este sitio o a otros. Las cookies publicitarias permiten a Google y a sus socios mostrar anuncios según esas visitas.</p>
<p>Puedes desactivar la publicidad personalizada en <a href="https://adssettings.google.com/" rel="noopener">Configuración de anuncios de Google</a> y, para otros proveedores, en <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>. Más información en <a href="https://policies.google.com/technologies/partner-sites?hl=es" rel="noopener">cómo usa Google los datos de sitios asociados</a>.</p>
<p>En el Espacio Económico Europeo, Reino Unido y Suiza se solicita tu consentimiento antes de usar cookies publicitarias personalizadas.</p>
<h2>Correos que nos envíes</h2><p>Usamos tu dirección y tu mensaje solo para responderte.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo al contacto indicado. También puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es/" rel="noopener">aepd.es</a>).</p>'''),
 dict(slug="politica-de-cookies", name="Política de cookies", title="Política de cookies | Tu Calculadora",
  description="Política de cookies de Tu Calculadora: qué son las cookies, cuáles puede usar la publicidad de Google y cómo gestionarlas o borrarlas.",
  body='''<h2>Qué es una cookie</h2><p>Es un pequeño archivo que un sitio guarda en tu dispositivo.</p>
<h2>Cookies que puede usar este sitio</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Tipo</th><th scope="col">Quién</th><th scope="col">Finalidad</th></tr></thead><tbody>
<tr><td>Consentimiento</td><td>Google (plataforma de consentimiento)</td><td>Recordar tu elección sobre cookies</td></tr>
<tr><td>Publicidad</td><td>Google y sus socios publicitarios</td><td>Mostrar y medir anuncios, evitar fraude</td></tr></tbody></table></div>
<p>Las calculadoras funcionan sin cookies propias.</p>
<h2>Cómo gestionarlas</h2>
<p>Puedes cambiar tu elección en el enlace «Configurar cookies» del pie de página, cuando la publicidad esté activa, o borrar y bloquear cookies desde los ajustes de tu navegador.</p>
<p>Detalles en la <a href="https://policies.google.com/technologies/cookies?hl=es" rel="noopener">política de cookies de Google</a> y en nuestra <a href="/politica-de-privacidad/">política de privacidad</a>.</p>'''),
 dict(slug="terminos-de-uso", name="Términos de uso", title="Términos de uso | Tu Calculadora",
  description="Términos de uso de Tu Calculadora: uso permitido de las herramientas, carácter informativo de los resultados y cambios en el servicio.",
  body='''<h2>Uso del sitio</h2><p>Puedes usar las calculadoras gratis para fines personales y profesionales. No está permitido copiar el sitio en bloque, atacar su funcionamiento ni automatizar clics en publicidad.</p>
<h2>Carácter informativo</h2><p>Los resultados no constituyen asesoramiento fiscal, financiero, jurídico ni médico. Comprueba las cifras importantes con un profesional o con el organismo competente.</p>
<h2>Contenido sobre apuestas</h2><p>La calculadora de apuestas está destinada solo a mayores de 18 años. El sitio no acepta apuestas ni actúa como operador.</p>
<h2>Cambios</h2><p>Podemos modificar las herramientas y estos términos. La versión publicada en esta página es la vigente.</p>'''),
]
