html = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Motor Toyota Corolla 2018 1.8L OEM | AutoPartes Caribe</title>
<meta name="description" content="Motor Toyota Corolla 2018 1.8L OEM reciclado. Grado A, 78,000 millas. Garantia LKQ. Envio al Caribe.">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0a0f1e;--teal:#00d4aa;--text:#e2e8f0;--muted:#94a3b8;--glass:rgba(255,255,255,0.06);--border:rgba(255,255,255,0.1)}
body{font-family:Inter,sans-serif;background:var(--navy);color:var(--text)}
.topbar{background:var(--teal);color:#000;text-align:center;padding:.5rem;font-weight:700;font-size:.82rem}
nav{background:rgba(10,15,30,.97);backdrop-filter:blur(20px);padding:1rem 2rem;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--border);position:sticky;top:0;z-index:100}
.logo{font-size:1.2rem;font-weight:900;color:var(--teal);text-decoration:none}
.breadcrumb{font-size:.8rem;color:var(--muted);padding:1rem 2rem}
.breadcrumb a{color:var(--teal);text-decoration:none}
.product-layout{display:grid;grid-template-columns:1fr 1fr;gap:3rem;max-width:1200px;margin:0 auto;padding:1rem 2rem 4rem}
/* GALERIA */
.gallery{display:flex;flex-direction:column;gap:1rem}
.main-img{background:linear-gradient(135deg,#0d1a2e,#1a2a40);border:1px solid var(--border);border-radius:20px;height:420px;display:flex;align-items:center;justify-content:center;font-size:6rem;position:relative;overflow:hidden}
.grade-badge{position:absolute;top:1rem;left:1rem;background:rgba(0,212,170,.9);color:#000;font-weight:800;padding:.3rem .8rem;border-radius:8px;font-size:.82rem}
.photo-note{position:absolute;bottom:1rem;left:1rem;right:1rem;background:rgba(0,0,0,.7);color:#94a3b8;font-size:.72rem;padding:.4rem .6rem;border-radius:6px;text-align:center}
.thumbs{display:flex;gap:.6rem}
.thumb{width:70px;height:70px;background:rgba(255,255,255,.06);border:2px solid var(--border);border-radius:10px;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:1.5rem;transition:border-color .2s}
.thumb.active{border-color:var(--teal)}
.thumb:hover{border-color:var(--teal)}
/* INFO */
.product-info{display:flex;flex-direction:column;gap:1.2rem}
.brand-tag{font-size:.75rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--teal)}
.product-title{font-size:1.7rem;font-weight:800;line-height:1.25}
.meta-row{display:flex;gap:1rem;align-items:center;flex-wrap:wrap}
.grade-pill{background:rgba(0,212,170,.15);border:1px solid rgba(0,212,170,.3);color:var(--teal);padding:.3rem .8rem;border-radius:8px;font-size:.78rem;font-weight:700}
.miles-pill{background:rgba(255,255,255,.06);border:1px solid var(--border);padding:.3rem .8rem;border-radius:8px;font-size:.78rem;font-weight:600}
.sku-row{font-size:.78rem;color:var(--muted)}
.sku-row span{color:var(--text);font-weight:600}
.price-box{background:rgba(0,212,170,.06);border:1px solid rgba(0,212,170,.2);border-radius:14px;padding:1.2rem}
.price{font-size:2.4rem;font-weight:900;color:var(--teal)}
.price-sub{font-size:.82rem;color:var(--muted);margin-top:.2rem}
.core-charge{background:rgba(245,158,11,.08);border:1px solid rgba(245,158,11,.3);border-radius:10px;padding:.8rem 1rem;font-size:.82rem}
.core-title{color:#f59e0b;font-weight:700;margin-bottom:.3rem}
.stock-row{display:flex;align-items:center;gap:.5rem;font-size:.88rem}
.stock-dot{width:10px;height:10px;background:#22c55e;border-radius:50%;box-shadow:0 0 8px #22c55e}
.ship-info{background:var(--glass);border:1px solid var(--border);border-radius:12px;padding:1rem}
.ship-info p{font-size:.82rem;color:var(--muted);line-height:1.7}
.ship-info strong{color:var(--text)}
.btn-buy{background:linear-gradient(135deg,var(--teal),#00b4d8);color:#000;border:none;padding:1rem;border-radius:12px;font-weight:800;font-size:1rem;cursor:pointer;font-family:inherit;width:100%;transition:opacity .2s}
.btn-buy:hover{opacity:.85}
.btn-wa{background:#25d366;color:#fff;border:none;padding:1rem;border-radius:12px;font-weight:700;font-size:.9rem;cursor:pointer;font-family:inherit;width:100%;transition:opacity .2s}
.btn-wa:hover{opacity:.85}
.seals{display:flex;gap:.5rem;flex-wrap:wrap}
.seal{background:rgba(255,255,255,.05);border:1px solid var(--border);border-radius:8px;padding:.4rem .7rem;font-size:.72rem;font-weight:600;color:var(--muted)}
/* TABS */
.tabs-section{max-width:1200px;margin:0 auto;padding:0 2rem 4rem}
.tab-nav{display:flex;gap:0;border-bottom:1px solid var(--border);margin-bottom:2rem}
.tab-btn{padding:.8rem 1.5rem;font-size:.88rem;font-weight:600;background:none;border:none;color:var(--muted);cursor:pointer;font-family:inherit;border-bottom:2px solid transparent;transition:all .2s}
.tab-btn.active{color:var(--teal);border-bottom-color:var(--teal)}
.tab-panel{display:none}
.tab-panel.active{display:block}
/* COMPAT TABLE */
.compat-table{width:100%;border-collapse:collapse;font-size:.88rem}
.compat-table th{background:rgba(0,212,170,.08);border:1px solid var(--border);padding:.7rem 1rem;text-align:left;color:var(--teal);font-weight:700}
.compat-table td{border:1px solid var(--border);padding:.7rem 1rem;color:var(--muted)}
.compat-table tr:hover td{background:rgba(255,255,255,.03)}
/* CROSS REF */
.crossref-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem}
.crossref-item{background:var(--glass);border:1px solid var(--border);border-radius:10px;padding:1rem}
.crossref-item .brand{font-size:.72rem;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.crossref-item .code{font-weight:700;font-size:1rem;margin-top:.2rem}
/* SPECS */
.specs-grid{display:grid;grid-template-columns:1fr 1fr;gap:.8rem}
.spec-row{display:flex;justify-content:space-between;align-items:center;padding:.7rem 1rem;background:var(--glass);border:1px solid var(--border);border-radius:10px;font-size:.86rem}
.spec-label{color:var(--muted)}
.spec-value{font-weight:600}
/* SHIPPING TAB */
.ship-steps{display:flex;flex-direction:column;gap:1rem}
.ship-step{display:flex;gap:1rem;align-items:flex-start;padding:1rem;background:var(--glass);border:1px solid var(--border);border-radius:12px}
.step-num{background:var(--teal);color:#000;width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:.82rem;flex-shrink:0}
.step-content h4{font-weight:700;font-size:.9rem;margin-bottom:.3rem}
.step-content p{font-size:.82rem;color:var(--muted);line-height:1.6}
/* REVIEWS */
.review-card{background:var(--glass);border:1px solid var(--border);border-radius:14px;padding:1.5rem;margin-bottom:1rem}
.review-header{display:flex;justify-content:space-between;margin-bottom:.6rem}
.reviewer{font-weight:700;font-size:.9rem}
.stars{color:#f59e0b}
.review-country{font-size:.75rem;color:var(--muted)}
.review-text{font-size:.85rem;color:var(--muted);line-height:1.6}
/* FOOTER */
footer{padding:2rem;border-top:1px solid var(--border);text-align:center;color:var(--muted);font-size:.8rem}
footer strong{color:var(--teal)}
.wa-float{position:fixed;bottom:2rem;right:2rem;background:#25d366;color:#fff;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.6rem;text-decoration:none;box-shadow:0 4px 20px rgba(37,211,102,.4);z-index:200}
@media(max-width:768px){.product-layout{grid-template-columns:1fr;gap:1.5rem}.specs-grid{grid-template-columns:1fr}.crossref-grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="topbar">🚚 ENVIO GRATIS EN 48 HORAS — Piezas LKQ Certificadas para el Caribe</div>
<nav>
  <a href="storefront.html" class="logo">⚡ AutoPartes Caribe</a>
  <a href="https://wa.me/18091234567" style="background:#25d366;color:#fff;padding:.5rem 1rem;border-radius:8px;text-decoration:none;font-weight:700;font-size:.85rem">💬 WhatsApp</a>
</nav>
<div class="breadcrumb">
  <a href="storefront.html">Inicio</a> › <a href="#">Motores</a> › <a href="#">Toyota</a> › Motor Corolla 2018
</div>

<div class="product-layout">
  <!-- GALERIA -->
  <div class="gallery">
    <div class="main-img" id="main-img">
      <span id="main-emoji">🔧</span>
      <div class="grade-badge">⭐ GRADO A</div>
      <div class="photo-note">* Foto de referencia. La pieza real puede variar en detalles cosmeticos.</div>
    </div>
    <div class="thumbs">
      <div class="thumb active" onclick="setImg(this,'🔧')">🔧</div>
      <div class="thumb" onclick="setImg(this,'⚙️')">⚙️</div>
      <div class="thumb" onclick="setImg(this,'🔩')">🔩</div>
      <div class="thumb" onclick="setImg(this,'📋')">📋</div>
    </div>
  </div>

  <!-- INFO -->
  <div class="product-info">
    <div class="brand-tag">Toyota · Motor · OEM Reciclado</div>
    <h1 class="product-title">Motor Toyota Corolla 2018<br>1.8L 4-Cilindros OEM</h1>
    <div class="meta-row">
      <div class="grade-pill">⭐ GRADO A</div>
      <div class="miles-pill">🏁 78,000 Millas</div>
      <div class="miles-pill">✓ LKQ Inspeccionado</div>
    </div>
    <div class="sku-row">
      SKU: <span>APC-ENG-TOY-COR18-A</span> &nbsp;|&nbsp; 
      Hollander: <span>HC-2892</span> &nbsp;|&nbsp; 
      OEM Toyota: <span>19000-37620</span>
    </div>
    <div class="price-box">
      <div class="price">$1,850<sup style="font-size:1.2rem">.00</sup></div>
      <div class="price-sub">USD · Incluye garantia de 6 meses · Core charge reembolsable</div>
    </div>
    <div class="core-charge">
      <div class="core-title">💡 Core Charge: $200 reembolsables</div>
      <p style="font-size:.8rem;color:#94a3b8">Devuelve tu motor viejo dentro de 30 dias y recibiras $200 de vuelta. Es un deposito de garantia de reciclaje, no un costo extra.</p>
    </div>
    <div class="stock-row">
      <div class="stock-dot"></div>
      <span>En stock — Despacho same-day si ordenas antes de las 3pm EST</span>
    </div>
    <div class="ship-info">
      <p><strong>Envio a tu pais:</strong><br>
      ✈️ <strong>Aereo</strong> 3-5 dias — Solo piezas hasta 50 lbs<br>
      🚢 <strong>Maritimo LTL</strong> 8-12 dias — Recomendado para motores<br>
      📦 LKQ despacha a Miami · Nosotros consolidamos y enviamos al Caribe</p>
    </div>
    <button class="btn-buy" onclick="comprar()">🛒 Ordenar Ahora — $1,850</button>
    <button class="btn-wa" onclick="window.open('https://wa.me/18091234567?text=Hola%2C%20quiero%20el%20Motor%20Toyota%20Corolla%202018%201.8L%20SKU%3A%20APC-ENG-TOY-COR18-A')">💬 Verificar disponibilidad por WhatsApp</button>
    <div class="seals">
      <div class="seal">✓ Garantia de Ajuste 100%</div>
      <div class="seal">✓ 6 Meses LKQ</div>
      <div class="seal">✓ 30 Dias Devolucion</div>
      <div class="seal">✓ Soporte Tecnico</div>
    </div>
  </div>
</div>

<!-- TABS SECTION -->
<div class="tabs-section">
  <div class="tab-nav">
    <button class="tab-btn active" onclick="showTab('compat',this)">Compatibilidad</button>
    <button class="tab-btn" onclick="showTab('crossref',this)">Referencias Cruzadas</button>
    <button class="tab-btn" onclick="showTab('specs',this)">Especificaciones</button>
    <button class="tab-btn" onclick="showTab('shipping',this)">Envio al Caribe</button>
    <button class="tab-btn" onclick="showTab('reviews',this)">Opiniones (12)</button>
  </div>

  <div id="tab-compat" class="tab-panel active">
    <p style="color:#94a3b8;font-size:.85rem;margin-bottom:1.2rem">Esta pieza es compatible con los siguientes vehiculos. Si tu auto no aparece en la lista, contactanos por WhatsApp.</p>
    <table class="compat-table">
      <thead><tr><th>Año</th><th>Marca</th><th>Modelo</th><th>Motor</th><th>Trim</th></tr></thead>
      <tbody>
        <tr><td>2017</td><td>Toyota</td><td>Corolla</td><td>1.8L L4</td><td>L, LE, SE, XLE, XSE</td></tr>
        <tr><td>2018</td><td>Toyota</td><td>Corolla</td><td>1.8L L4</td><td>L, LE, SE, XLE, XSE</td></tr>
        <tr><td>2019</td><td>Toyota</td><td>Corolla</td><td>1.8L L4</td><td>L, LE, SE, XLE, XSE</td></tr>
        <tr><td>2017</td><td>Toyota</td><td>Corolla iM</td><td>1.8L L4</td><td>Base</td></tr>
        <tr><td>2018</td><td>Toyota</td><td>Corolla iM</td><td>1.8L L4</td><td>Base</td></tr>
        <tr><td>2017</td><td>Toyota</td><td>Corolla IM</td><td>1.8L L4</td><td>Base</td></tr>
      </tbody>
    </table>
    <p style="color:#94a3b8;font-size:.78rem;margin-top:1rem">* Codigo Hollander: HC-2892 — Compatible con intercambio entre estos modelos.</p>
  </div>

  <div id="tab-crossref" class="tab-panel">
    <p style="color:#94a3b8;font-size:.85rem;margin-bottom:1.5rem">Esta pieza reemplaza los siguientes numeros de parte OEM y aftermarket:</p>
    <div class="crossref-grid">
      <div class="crossref-item"><div class="brand">Toyota OEM</div><div class="code">19000-37620</div></div>
      <div class="crossref-item"><div class="brand">Toyota OEM Alt</div><div class="code">19000-37621</div></div>
      <div class="crossref-item"><div class="brand">Hollander</div><div class="code">HC-2892</div></div>
      <div class="crossref-item"><div class="brand">A1 Cardone</div><div class="code">61-1979</div></div>
      <div class="crossref-item"><div class="brand">Jasper Engines</div><div class="code">JAS-TOY-1.8-18</div></div>
    </div>
    <p style="color:#94a3b8;font-size:.78rem;margin-top:1.5rem">💡 Tip: Usa el numero OEM para confirmar con tu mecanico antes de ordenar.</p>
  </div>

  <div id="tab-specs" class="tab-panel">
    <div class="specs-grid">
      <div class="spec-row"><span class="spec-label">Tipo</span><span class="spec-value">Motor Completo</span></div>
      <div class="spec-row"><span class="spec-label">Cilindrada</span><span class="spec-value">1.8L (1794cc)</span></div>
      <div class="spec-row"><span class="spec-label">Cilindros</span><span class="spec-value">4 en linea</span></div>
      <div class="spec-row"><span class="spec-label">Combustible</span><span class="spec-value">Gasolina</span></div>
      <div class="spec-row"><span class="spec-label">Transmision orig.</span><span class="spec-value">Automatica CVT</span></div>
      <div class="spec-row"><span class="spec-label">Millas verificadas</span><span class="spec-value">78,000 mi</span></div>
      <div class="spec-row"><span class="spec-label">Grado LKQ</span><span class="spec-value">A — Excelente</span></div>
      <div class="spec-row"><span class="spec-label">Condicion</span><span class="spec-value">OEM Reciclado</span></div>
      <div class="spec-row"><span class="spec-label">Potencia orig.</span><span class="spec-value">132 hp @ 6,000 rpm</span></div>
      <div class="spec-row"><span class="spec-label">Torque orig.</span><span class="spec-value">128 lb-ft @ 4,400 rpm</span></div>
      <div class="spec-row"><span class="spec-label">Peso aprox.</span><span class="spec-value">~300 lbs (136 kg)</span></div>
      <div class="spec-row"><span class="spec-label">Garantia</span><span class="spec-value">6 meses LKQ</span></div>
    </div>
  </div>

  <div id="tab-shipping" class="tab-panel">
    <div class="ship-steps">
      <div class="ship-step">
        <div class="step-num">1</div>
        <div class="step-content">
          <h4>Ordenas en nuestra tienda</h4>
          <p>Recibes confirmacion inmediata. Si ordenas antes de las 3pm EST, LKQ despacha el mismo dia desde su almacen mas cercano.</p>
        </div>
      </div>
      <div class="ship-step">
        <div class="step-num">2</div>
        <div class="step-content">
          <h4>LKQ despacha a Miami HUB (1-2 dias)</h4>
          <p>Flete LTL terrestre USA. El motor viaja asegurado en pallet. Recibiras numero de tracking automaticamente.</p>
        </div>
      </div>
      <div class="ship-step">
        <div class="step-num">3</div>
        <div class="step-content">
          <h4>Consolidacion en Miami (1 dia)</h4>
          <p>Nuestro freight forwarder en Miami recibe, inspecciona y prepara para envio maritimo al Caribe.</p>
        </div>
      </div>
      <div class="ship-step">
        <div class="step-num">4</div>
        <div class="step-content">
          <h4>Envio maritimo al Caribe (8-12 dias)</h4>
          <p>🇩🇴 RD: BM Cargo / CPS — 🇵🇷 Puerto Rico: directo (no hay aduana) — 🇯🇲 Jamaica: Cargo Air — 🇹🇹 Trinidad: Seaboard</p>
        </div>
      </div>
      <div class="ship-step">
        <div class="step-num">5</div>
        <div class="step-content">
          <h4>Tu recibes con tracking completo</h4>
          <p>Te enviamos tracking en cada etapa por WhatsApp. Tiempo total estimado: 12-16 dias habiles.</p>
        </div>
      </div>
    </div>
    <div style="background:rgba(245,158,11,.08);border:1px solid rgba(245,158,11,.3);border-radius:12px;padding:1rem;margin-top:1.5rem;font-size:.83rem;color:#94a3b8">
      <strong style="color:#f59e0b">💡 Core Charge — Como recuperar tus $200:</strong><br>
      Cuando recibes el motor nuevo, empaca tu motor viejo en la misma caja, contactanos por WhatsApp y coordinamos el retiro. Recibes $200 de vuelta en 15 dias.
    </div>
  </div>

  <div id="tab-reviews" class="tab-panel">
    <div class="review-card">
      <div class="review-header">
        <div>
          <div class="reviewer">Carlos M.</div>
          <div class="review-country">🇩🇴 Santo Domingo, RD · Toyota Corolla 2018</div>
        </div>
        <div class="stars">★★★★★</div>
      </div>
      <div class="review-text">"Llego en perfectas condiciones. Mi mecanico lo instalo sin ninguna modificacion. Motor corre como nuevo. El soporte por WhatsApp estuvo excelente, me avisaron de cada paso."</div>
    </div>
    <div class="review-card">
      <div class="review-header">
        <div>
          <div class="reviewer">Miguel A.</div>
          <div class="review-country">🇵🇷 San Juan, Puerto Rico · Toyota Corolla 2017</div>
        </div>
        <div class="stars">★★★★★</div>
      </div>
      <div class="review-text">"Primero verifique la compatibilidad por WhatsApp con el VIN de mi carro. Me confirmaron en menos de una hora. El motor llego en 5 dias. Excelente servicio."</div>
    </div>
    <div class="review-card">
      <div class="review-header">
        <div>
          <div class="reviewer">Roberto J.</div>
          <div class="review-country">🇯🇲 Kingston, Jamaica · Toyota Corolla iM 2017</div>
        </div>
        <div class="stars">★★★★☆</div>
      </div>
      <div class="review-text">"El motor es grado A como lo anunciaron. Tardo 14 dias en llegar a Kingston pero eso es lo normal para maritimo. Lo recomiendo, precios mucho mejor que los dealers locales."</div>
    </div>
  </div>
</div>

<a href="https://wa.me/18091234567?text=Hola%2C%20quiero%20el%20Motor%20Toyota%20Corolla%202018%201.8L%20OEM" class="wa-float">💬</a>
<footer><strong>AutoPartes Caribe</strong> · Proveedor LKQ Drop Ship · HUB Miami, FL · Enviamos a RD, PR, Jamaica y Trinidad</footer>

<script>
function setImg(el,emoji){document.querySelectorAll(".thumb").forEach(function(t){t.classList.remove("active")});el.classList.add("active");document.getElementById("main-emoji").textContent=emoji}
function showTab(id,btn){document.querySelectorAll(".tab-panel").forEach(function(p){p.classList.remove("active")});document.querySelectorAll(".tab-btn").forEach(function(b){b.classList.remove("active")});document.getElementById("tab-"+id).classList.add("active");btn.classList.add("active")}
function comprar(){alert("Sistema de pago en configuracion.\\nContacta por WhatsApp para ordenar ahora:\\n+1 809-123-4567\\nSKU: APC-ENG-TOY-COR18-A")}
</script>
</body>
</html>"""

with open("C:/Users/jorgi/OneDrive/Desktop/Emarket/dashboard/product.html","w",encoding="utf-8") as f:
    f.write(html)
print("OK", len(html), "chars")
