CATS = [
    ("Motores","cat_motor","+1,200"),
    ("Transmisiones","cat_transmision","+850"),
    ("Frenos","cat_frenos","+3,400"),
    ("Suspension","cat_suspension","+2,100"),
    ("Luces LED","cat_luces","+1,800"),
    ("Alternadores","cat_alternador","+620"),
    ("Modulos ECU","cat_ecu","+940"),
    ("Carroceria","cat_carroceria","+4,200"),
    ("Direccion","cat_direccion","+780"),
    ("Radiadores","cat_radiador","+560"),
    ("Motor Arranque","cat_arranque","+490"),
    ("Ejes CV","cat_ejes","+1,100"),
    ("Bomba Combustible","cat_bomba_combustible","+730"),
    ("Compresor A/C","cat_compresor_ac","+410"),
    ("Airbags","cat_airbag","+320"),
    ("Diferencial","cat_diferencial","+280"),
]

INV = {
    "Motores":[("Motor Toyota Corolla 2018 1.8L OEM","A","78,000","$1,850","🔧"),("Motor Honda Civic 2019 1.5L Turbo","A","62,000","$2,100","🔧"),("Motor Toyota Camry 2017 2.5L","B","112,000","$1,450","🔧"),("Motor Hyundai Elantra 2016 2.0L","A","88,000","$1,200","🔧")],
    "Transmisiones":[("Trans. Auto Toyota Camry 2018","A","71,000","$1,600","⚙️"),("CVT Honda CR-V 2019","A","55,000","$1,900","⚙️"),("Trans. Nissan Altima 2017","B","98,000","$950","⚙️")],
    "Frenos":[("Caliper Toyota Corolla 2016-19","A","45,000","$95","🛑"),("Kit Rotores Honda Civic 2018","A","N/A","$145","🛑"),("Caliper Hyundai Sonata 2017","A","38,000","$85","🛑")],
    "Suspension":[("Strut Toyota RAV4 2018 Del.","A","67,000","$185","🛞"),("Control Arm Honda Accord 2017","A","54,000","$120","🛞"),("Coil Spring Nissan Rogue 2019","B","89,000","$75","🛞")],
    "Luces LED":[("Faro LED Toyota Corolla 2017 Izq","A","N/A","$220","💡"),("Faro LED Honda Civic 2018 Der","A","N/A","$245","💡"),("Luz Trasera Hyundai Elantra 2017","A","N/A","$110","💡")],
    "Alternadores":[("Alternador Toyota Corolla 1.8L 2016-19","A","72,000","$145","⚡"),("Alternador Honda Civic 2018 1.5T","A","61,000","$165","⚡"),("Alternador Nissan Altima 2.5L 2017","B","95,000","$110","⚡")],
    "Modulos ECU":[("ECU Toyota Corolla 2018 1.8L","A","78,000","$285","🖥️"),("BCM Honda Civic 2019","A","55,000","$320","🖥️"),("PCM Hyundai Sonata 2017","A","84,000","$260","🖥️")],
    "Carroceria":[("Capo Toyota Camry 2018-2020","A","N/A","$340","🚗"),("Fender Honda CR-V 2017 Der","A","N/A","$185","🚗"),("Puerta Trasera Corolla 2019","B","N/A","$220","🚗")],
    "Direccion":[("Bomba Direccion Toyota Camry 2017","A","66,000","$175","🔩"),("Rack y Pinion Honda Accord 2018","A","74,000","$320","🔩"),("Bomba Direccion Hyundai Sonata 2016","B","101,000","$130","🔩")],
    "Radiadores":[("Radiador Toyota Corolla 2016-19","A","N/A","$145","🌡️"),("Radiador Honda CR-V 2018","A","N/A","$165","🌡️"),("Radiador Nissan Rogue 2017","B","N/A","$110","🌡️")],
    "Motor Arranque":[("Arranque Toyota Camry 2018","A","82,000","$95","🔑"),("Arranque Honda Civic 2019","A","57,000","$110","🔑"),("Arranque Hyundai Elantra 2017","B","99,000","$75","🔑")],
    "Ejes CV":[("Eje CV Toyota Corolla 2017 Del Izq","A","71,000","$120","↔️"),("Eje CV Honda Civic 2018 Del Der","A","63,000","$135","↔️"),("Eje CV Nissan Altima 2017","B","95,000","$90","↔️")],
    "Bomba Combustible":[("Bomba Combustible Toyota Camry 2018","A","78,000","$145","⛽"),("Bomba Honda Accord 2017","A","64,000","$160","⛽"),("Bomba Hyundai Sonata 2016","B","103,000","$110","⛽")],
    "Compresor A/C":[("Compresor A/C Toyota RAV4 2018","A","67,000","$285","❄️"),("Compresor Honda CR-V 2019","A","52,000","$310","❄️"),("Compresor Nissan Rogue 2017","B","91,000","$220","❄️")],
    "Airbags":[("Airbag Volante Toyota Corolla 2018","A","78,000","$195","🎈"),("Modulo Airbag Honda Civic 2019","A","55,000","$245","🎈"),("Airbag Pasajero Hyundai Sonata 2017","B","87,000","$165","🎈")],
    "Diferencial":[("Diferencial Trasero Toyota RAV4 2018","A","68,000","$650","⚙️"),("Diferencial Nissan Pathfinder 2017","A","74,000","$720","⚙️"),("Diferencial Toyota 4Runner 2016","B","112,000","$490","⚙️")],
}

def card(name, img, count):
    return f'''    <a class="cat-card" href="#" onclick="openCat('{name}','{img}',event)">
      <img class="cat-img" src="img/{img}.png" alt="{name}">
      <div class="cat-name">{name}</div><div class="cat-count">{count} disponibles</div>
    </a>'''

def prod_item(t, g, mi, p, ico):
    pill = "pill-a" if g == "A" else "pill-b"
    return f'<a href="product.html" class="prod-item"><div class="prod-item-img">{ico}</div><div class="prod-info"><div class="prod-title">{t}</div><div class="prod-meta"><span class="pill {pill}">Grado {g}</span><span class="pill pill-m">{mi} mi</span></div></div><div class="prod-price">{p}</div></a>'

inv_js_parts = []
for k, items in INV.items():
    rows = ",".join([f'{{t:"{t}",g:"{g}",mi:"{mi}",p:"{p}",ico:"{ico}"}}' for t,g,mi,p,ico in items])
    inv_js_parts.append(f'"{k}":[{rows}]')
inv_js = "{" + ",\n".join(inv_js_parts) + "}"

cards_html = "\n".join([card(n, i, c) for n, i, c in CATS])

html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>AutoPartes Caribe | Piezas OEM y Recicladas para tu Auto</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
:root{{--navy:#0a0f1e;--teal:#00d4aa;--text:#e2e8f0;--muted:#94a3b8;--glass:rgba(255,255,255,0.06);--border:rgba(255,255,255,0.1)}}
body{{font-family:Inter,sans-serif;background:var(--navy);color:var(--text)}}
.topbar{{background:var(--teal);color:#000;text-align:center;padding:.5rem;font-weight:700;font-size:.82rem}}
nav{{background:rgba(10,15,30,.97);backdrop-filter:blur(20px);padding:1rem 2rem;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--border);position:sticky;top:0;z-index:100}}
.logo{{font-size:1.2rem;font-weight:900;color:var(--teal);text-decoration:none}}
.wa-btn{{background:#25d366;color:#fff;padding:.5rem 1rem;border-radius:8px;text-decoration:none;font-weight:700;font-size:.85rem}}
.hero{{background:linear-gradient(160deg,#0a0f1e,#0d1a2e);padding:4rem 2rem 3rem;text-align:center;position:relative;overflow:hidden}}
.hero::before{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse 70% 50% at 50% 0%,rgba(0,212,170,.12),transparent);pointer-events:none}}
.hero-badge{{display:inline-block;background:rgba(0,212,170,.15);border:1px solid rgba(0,212,170,.3);color:var(--teal);padding:.35rem .9rem;border-radius:99px;font-size:.78rem;font-weight:700;margin-bottom:1.2rem}}
.hero h1{{font-size:clamp(1.7rem,4vw,3rem);font-weight:900;margin-bottom:.7rem;line-height:1.15}}
.hero h1 span{{color:var(--teal)}}
.hero p{{color:var(--muted);font-size:.95rem;margin-bottom:2rem}}
.finder{{background:rgba(255,255,255,.07);border:1px solid var(--border);border-radius:20px;padding:1.8rem;max-width:820px;margin:0 auto}}
.finder-top{{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:.8rem;margin-bottom:1rem}}
.finder-top span{{font-weight:800;font-size:1rem}}
.tabs{{display:flex;gap:.4rem}}
.tab{{padding:.35rem .8rem;border-radius:8px;font-size:.78rem;font-weight:600;cursor:pointer;border:1px solid var(--border);color:var(--muted);background:none;font-family:inherit}}
.tab.on{{background:var(--teal);color:#000;border-color:var(--teal)}}
.frow{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.7rem;margin-bottom:1rem}}
.frow select,.frow input{{background:rgba(255,255,255,.06);border:1px solid var(--border);color:var(--text);padding:.75rem .9rem;border-radius:10px;font-size:.88rem;font-family:inherit;outline:none;width:100%}}
.frow select:focus,.frow input:focus{{border-color:var(--teal)}}
.frow option{{background:#1a2235}}
.sbtn{{background:linear-gradient(135deg,var(--teal),#00b4d8);color:#000;border:none;padding:.85rem;border-radius:12px;font-weight:800;font-size:.95rem;cursor:pointer;width:100%;font-family:inherit}}
.trust{{display:flex;justify-content:center;gap:2rem;flex-wrap:wrap;padding:1.5rem 2rem;background:#07101d;border-top:1px solid var(--border);border-bottom:1px solid var(--border);font-size:.82rem;font-weight:600}}
.cat-section{{padding:4rem 2rem;background:#0d1220}}
.cat-section h2{{text-align:center;font-size:1.8rem;font-weight:800;margin-bottom:.4rem}}
.cat-section>p{{text-align:center;color:var(--muted);margin-bottom:2.5rem;font-size:.9rem}}
.cat-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(155px,1fr));gap:1px;max-width:1200px;margin:0 auto;background:var(--border);border:1px solid var(--border);border-radius:16px;overflow:hidden}}
.cat-card{{background:#111827;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:1.4rem .8rem 1rem;cursor:pointer;transition:background .2s;text-decoration:none;color:var(--text);gap:.7rem}}
.cat-card:hover{{background:#1a2540}}
.cat-card:hover .cat-name{{color:var(--teal)}}
.cat-img{{width:100px;height:82px;object-fit:contain;transition:transform .25s}}
.cat-card:hover .cat-img{{transform:scale(1.08)}}
.cat-name{{font-size:.82rem;font-weight:700;text-align:center;line-height:1.3}}
.cat-count{{font-size:.7rem;color:var(--muted)}}
.modal-overlay{{display:none;position:fixed;inset:0;background:rgba(0,0,0,.75);z-index:500;align-items:center;justify-content:center;padding:1rem}}
.modal-overlay.open{{display:flex}}
.modal{{background:#111827;border:1px solid var(--border);border-radius:20px;width:100%;max-width:680px;max-height:88vh;overflow-y:auto;padding:2rem;position:relative}}
.modal-close{{position:absolute;top:1rem;right:1rem;background:none;border:none;color:var(--muted);font-size:1.4rem;cursor:pointer}}
.modal-header{{display:flex;align-items:center;gap:1rem;margin-bottom:1.5rem}}
.modal-header img{{width:65px;height:55px;object-fit:contain;background:#1a2235;border-radius:8px;padding:4px}}
.modal-header h2{{font-size:1.2rem;font-weight:800}}
.modal-header p{{color:var(--muted);font-size:.8rem;margin-top:.2rem}}
.prod-list{{display:flex;flex-direction:column;gap:.7rem}}
.prod-item{{display:flex;align-items:center;gap:1rem;background:var(--glass);border:1px solid var(--border);border-radius:12px;padding:.9rem;cursor:pointer;transition:border-color .2s;text-decoration:none;color:var(--text)}}
.prod-item:hover{{border-color:var(--teal)}}
.prod-item-img{{width:50px;height:44px;object-fit:contain;flex-shrink:0;background:#1a2235;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:1.6rem}}
.prod-info{{flex:1}}
.prod-title{{font-weight:700;font-size:.85rem;margin-bottom:.3rem}}
.prod-meta{{display:flex;gap:.5rem;flex-wrap:wrap}}
.pill{{font-size:.7rem;padding:.15rem .45rem;border-radius:5px;font-weight:600}}
.pill-a{{background:rgba(0,212,170,.15);color:var(--teal);border:1px solid rgba(0,212,170,.3)}}
.pill-b{{background:rgba(245,158,11,.12);color:#f59e0b;border:1px solid rgba(245,158,11,.3)}}
.pill-m{{background:rgba(255,255,255,.06);color:var(--muted);border:1px solid rgba(255,255,255,.1)}}
.prod-price{{font-weight:900;color:var(--teal);font-size:.95rem;white-space:nowrap}}
.modal-wa{{display:block;text-align:center;background:#25d366;color:#fff;padding:.8rem;border-radius:12px;font-weight:700;font-size:.88rem;text-decoration:none;margin-top:1.2rem}}
.promise{{padding:4rem 2rem}}
.promise h2{{text-align:center;font-size:1.8rem;font-weight:800;margin-bottom:2.5rem}}
.promise-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:1.2rem;max-width:900px;margin:0 auto}}
.promise-card{{background:var(--glass);border:1px solid var(--border);border-radius:16px;padding:1.8rem;text-align:center}}
.promise-card .ico{{font-size:2rem;margin-bottom:.8rem}}
.promise-card h3{{font-weight:700;margin-bottom:.4rem;font-size:.92rem}}
.promise-card p{{color:var(--muted);font-size:.8rem;line-height:1.6}}
.seal{{display:inline-block;background:rgba(0,212,170,.1);color:var(--teal);border:1px solid rgba(0,212,170,.3);padding:.15rem .45rem;border-radius:5px;font-size:.68rem;font-weight:700;margin-top:.6rem}}
.wa-float{{position:fixed;bottom:2rem;right:2rem;background:#25d366;color:#fff;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.6rem;text-decoration:none;box-shadow:0 4px 20px rgba(37,211,102,.4);z-index:300}}
footer{{padding:2rem;border-top:1px solid var(--border);text-align:center;color:var(--muted);font-size:.8rem;line-height:2}}
footer strong{{color:var(--teal)}}
@media(max-width:600px){{.cat-grid{{grid-template-columns:repeat(2,1fr)}}.frow{{grid-template-columns:1fr}}.trust{{gap:1rem}}}}
</style>
</head>
<body>
<div class="topbar">🚚 ENVIO GRATIS EN 48 HORAS — Piezas LKQ Certificadas · +9 Millones de Referencias 🌴</div>
<nav>
  <a href="storefront.html" class="logo">⚡ AutoPartes Caribe</a>
  <a href="https://wa.me/18091234567" class="wa-btn">💬 WhatsApp</a>
</nav>
<section class="hero">
  <div class="hero-badge">✓ Proveedor Oficial LKQ Drop Ship · Grado A Certificado</div>
  <h1>Encuentra la pieza exacta<br>para <span>tu vehiculo</span></h1>
  <p>Busca por VIN, Año/Marca/Modelo o haz clic en tu categoria. Envio al Caribe en 5-10 dias.</p>
  <div class="finder">
    <div class="finder-top">
      <span>🔍 Buscar mi pieza</span>
      <div class="tabs">
        <button class="tab on" id="t-ymm" onclick="sw('ymm')">Año/Marca/Modelo</button>
        <button class="tab" id="t-vin" onclick="sw('vin')">VIN</button>
        <button class="tab" id="t-hol" onclick="sw('hol')">Hollander</button>
      </div>
    </div>
    <div id="p-ymm"><div class="frow">
      <select id="yr"><option value="">-- Año --</option></select>
      <select id="mk" disabled><option value="">-- Marca --</option></select>
      <select id="mo" disabled><option value="">-- Modelo --</option></select>
      <select><option value="">-- Tipo de pieza --</option><option>Motor</option><option>Transmision</option><option>Suspension</option><option>Frenos</option><option>Luces</option><option>ECU</option><option>Carroceria</option><option>Alternador</option><option>Direccion</option><option>Radiador</option><option>Arranque</option><option>Eje CV</option><option>Bomba Combustible</option><option>Compresor AC</option><option>Airbag</option><option>Diferencial</option></select>
    </div></div>
    <div id="p-vin" style="display:none"><div class="frow"><input type="text" placeholder="VIN (17 caracteres)" maxlength="17" style="grid-column:1/-1"></div></div>
    <div id="p-hol" style="display:none"><div class="frow"><input type="text" placeholder="Codigo Hollander o numero OEM" style="grid-column:1/-1"></div></div>
    <button class="sbtn" onclick="buscar()">🔎 Buscar Piezas Disponibles</button>
  </div>
</section>
<div class="trust">
  <span>✅ Garantia ajuste 100%</span>
  <span>🚚 Same-day antes 3pm EST</span>
  <span>🔒 LKQ Grado A certificado</span>
  <span>💬 Soporte WhatsApp 24/7</span>
  <span>🔄 30 dias devolucion</span>
</div>
<section class="cat-section">
  <h2>Compra por Categoria</h2>
  <p>Haz clic en la pieza que necesitas — inventario LKQ en tiempo real</p>
  <div class="cat-grid">
{cards_html}
  </div>
</section>
<div class="modal-overlay" id="modal" onclick="closeIfBg(event)">
  <div class="modal">
    <button class="modal-close" onclick="closeModal()">✕</button>
    <div class="modal-header">
      <img id="m-img" src="" alt="">
      <div><h2 id="m-title"></h2><p id="m-sub">Inventario LKQ disponible</p></div>
    </div>
    <div class="prod-list" id="m-list"></div>
    <a id="m-wa" href="#" class="modal-wa" target="_blank">💬 Consultar disponibilidad por WhatsApp</a>
  </div>
</div>
<section class="promise">
  <h2>Nuestra Promesa</h2>
  <div class="promise-grid">
    <div class="promise-card"><div class="ico">🎯</div><h3>Garantia de Ajuste</h3><p>Si la pieza no le queda, la reemplazamos o devolvemos tu dinero completo.</p><span class="seal">AJUSTE 100%</span></div>
    <div class="promise-card"><div class="ico">🔍</div><h3>Pieza Inspeccionada</h3><p>Solo Grado A y B. Millaje verificado y fotos del auto donante incluidas.</p><span class="seal">LKQ INSPECTED</span></div>
    <div class="promise-card"><div class="ico">💬</div><h3>Soporte por VIN</h3><p>Escribe el VIN por WhatsApp. Verificamos compatibilidad antes de que pagues.</p><span class="seal">RESPUESTA 1 HORA</span></div>
    <div class="promise-card"><div class="ico">🔄</div><h3>30 Dias Proteccion</h3><p>Si llega danada, tienes 30 dias. Gestionamos el reclamo con LKQ sin costo.</p><span class="seal">30 DIAS COBERTURA</span></div>
  </div>
</section>
<a href="https://wa.me/18091234567?text=Hola%2C%20busco%20una%20pieza%20para%20mi%20auto" class="wa-float">💬</a>
<footer><strong>AutoPartes Caribe</strong> · Proveedor Oficial LKQ Drop Ship · HUB Miami, FL<br>Enviamos a 🇩🇴 RD · 🇵🇷 Puerto Rico · 🇯🇲 Jamaica · 🇹🇹 Trinidad</footer>
<script>
var YR=document.getElementById("yr"),MK=document.getElementById("mk"),MO=document.getElementById("mo");
var MAKES={{Toyota:["Corolla","Camry","RAV4","Highlander","Tacoma"],Honda:["Civic","Accord","CR-V","Pilot","HR-V"],Hyundai:["Sonata","Elantra","Tucson","Santa Fe"],Kia:["Optima","K5","Sportage","Sorento"],Nissan:["Altima","Sentra","Rogue","Pathfinder"],Chevrolet:["Malibu","Equinox","Cruze","Silverado"]}};
for(var y=2024;y>=2005;y--){{var o=document.createElement("option");o.value=y;o.text=y;YR.add(o)}}
YR.onchange=function(){{MK.innerHTML="<option value=''>-- Marca --</option>";Object.keys(MAKES).forEach(function(m){{var op=document.createElement("option");op.value=m;op.text=m;MK.add(op)}});MK.disabled=false;MO.disabled=true}};
MK.onchange=function(){{MO.innerHTML="<option value=''>-- Modelo --</option>";(MAKES[MK.value]||[]).forEach(function(m){{var op=document.createElement("option");op.value=m;op.text=m;MO.add(op)}});MO.disabled=false}};
function sw(t){{["ymm","vin","hol"].forEach(function(n){{document.getElementById("p-"+n).style.display=n===t?"block":"none";document.getElementById("t-"+n).classList.remove("on")}});document.getElementById("t-"+t).classList.add("on")}}
function buscar(){{alert("Conecta las credenciales LKQ API para busqueda en tiempo real.\\nContacta: WhatsApp +1 809-123-4567")}}
var INV={inv_js};
function openCat(name,imgKey,e){{
  e.preventDefault();
  document.getElementById("m-title").textContent=name;
  document.getElementById("m-img").src="img/"+imgKey+".png";
  var items=INV[name]||[];
  document.getElementById("m-list").innerHTML=items.map(function(p){{
    var pill=p.g==="A"?"pill-a":"pill-b";
    return '<a href="product.html" class="prod-item"><div class="prod-item-img">'+p.ico+'</div><div class="prod-info"><div class="prod-title">'+p.t+'</div><div class="prod-meta"><span class="pill '+pill+'">Grado '+p.g+'</span><span class="pill pill-m">'+p.mi+' mi</span></div></div><div class="prod-price">'+p.p+'</div></a>';
  }}).join("");
  document.getElementById("m-wa").href="https://wa.me/18091234567?text="+encodeURIComponent("Hola, busco "+name+" en tu catalogo LKQ");
  document.getElementById("modal").classList.add("open");
  document.body.style.overflow="hidden";
}}
function closeModal(){{document.getElementById("modal").classList.remove("open");document.body.style.overflow=""}}
function closeIfBg(e){{if(e.target===document.getElementById("modal"))closeModal()}}
document.addEventListener("keydown",function(e){{if(e.key==="Escape")closeModal()}});
</script>
</body>
</html>"""

with open("C:/Users/jorgi/OneDrive/Desktop/Emarket/dashboard/storefront.html","w",encoding="utf-8") as f:
    f.write(html)
print("OK", len(html), "chars", len(CATS), "categorias")
