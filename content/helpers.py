def field(id, label, value="", suffix="", mode="decimal", hint=""):
    suf = f'<span class="suffix" aria-hidden="true">{suffix}</span>' if suffix else ""
    h = f'<small>{hint}</small>' if hint else ""
    return (f'<div class="field" id="{id}-wrap"><label for="{id}" id="{id}-label">{label}</label>'
            f'<div class="control"><input id="{id}" type="text" inputmode="{mode}" autocomplete="off" value="{value}">{suf}</div>{h}</div>')

def select(id, label, options, selected=None):
    opts = "".join(f'<option value="{v}"{" selected" if v == selected else ""}>{t}</option>' for v, t in options)
    return f'<div class="field" id="{id}-wrap"><label for="{id}">{label}</label><div class="control"><select id="{id}">{opts}</select></div></div>'

def row(label, id, label_id=""):
    lid = f' id="{label_id}"' if label_id else ""
    return f'<div class="line"><dt{lid}>{label}</dt><dd id="{id}">–</dd></div>'

def calc(inputs, label, rows, button="Calcular", extra=""):
    return f'''<form id="calc" class="calc" novalidate>
<div class="calc-in">{inputs}<p id="calc-error" class="error" role="alert" hidden></p><button type="submit" class="btn">{button}</button></div>
<div class="calc-out" id="results">
<div class="screen" aria-live="polite"><span class="screen-label" id="main-label">{label}</span><output class="screen-value" id="main">–</output>{extra}</div>
<dl class="receipt">{rows}</dl>
</div>
</form>
<noscript><p class="note">Activa JavaScript para usar la calculadora.</p></noscript>'''

def table(headers, rows, caption=""):
    cap = f"<caption>{caption}</caption>" if caption else ""
    head = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table>{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'

def es(n, d=2):
    s = f"{n:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def cuota(p, rate, months):
    r = rate / 1200
    return p * r / (1 - (1 + r) ** -months)
