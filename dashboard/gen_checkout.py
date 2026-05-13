h="""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Checkout | AutoPartes Caribe</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script src="https://js.stripe.com/v3/"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0a0f1e;--teal:#00d4aa;--text:#e2e8f0;--muted:#94a3b8;--border:rgba(255,255,255,.1);--glass:rgba(255,255,255,.04)}
body{font-family:Inter,sans-serif;background:var(--navy);color:var(--text);min-height:100vh}
.topbar{background:var(--teal);color:#000;text-align:center;padding:.45rem;font-weight:700;font-size:.8rem}
nav{background:rgba(10,15,30,.97);border-bottom:1px solid var(--border);padding:.9rem 2rem;display:flex;align-items:center;justify-content:space-between}
.logo{font-size:1.1rem;font-weight:900;color:var(--teal);text-decoration:none}
.secure{font-size:.78rem;color:var(--muted);display:flex;align-items:center;gap:.4rem}
.breadcrumb{padding:.8rem 2rem;font-size:.78rem;color:var(--muted)}
.breadcrumb a{color:var(--teal);text-decoration:none}
.layout{display:grid;grid-template-columns:1fr 400px;gap:2rem;max-width:1100px;margin:0 auto;padding:1.5rem 2rem 4rem}
/* ORDER SUMMARY */
.summary{background:rgba(255,255,255,.03);border:1px solid var(--border);border-radius:18px;padding:1.8rem;position:sticky;top:1.5rem}
.summary h2{font-size:1rem;font-weight:700;margin-bottom:1.5rem;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.order-item{display:flex;gap:1rem;align-items:center;padding:1rem 0;border-bottom:1px solid var(--border)}
.order-item:last-of-type{border-bottom:none}
.item-img{width:60px;height:52px;background:#1a2235;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:1.8rem;flex-shrink:0}
.item-info{flex:1}
.item-name{font-weight:700;font-size:.88rem;margin-bottom:.2rem}
.item-meta{font-size:.75rem;color:var(--muted)}
.item-price{font-weight:800;font-size:.95rem;color:var(--teal)}
.totals{margin-top:1.2rem;display:flex;flex-direction:column;gap:.5rem}
.total-row{display:flex;justify-content:space-between;font-size:.85rem}
.total-row.big{font-size:1.1rem;font-weight:800;padding-top:.8rem;border-top:1px solid var(--border);margin-top:.3rem}
.total-row span:last-child{color:var(--teal)}
.core-note{background:rgba(245,158,11,.07);border:1px solid rgba(245,158,11,.25);border-radius:10px;padding:.7rem .9rem;font-size:.75rem;color:#f59e0b;margin-top:1rem}
/* FORM */
.form-section{display:flex;flex-direction:column;gap:1.8rem}
.form-card{background:var(--glass);border:1px solid var(--border);border-radius:16px;padding:1.6rem}
.form-card h3{font-size:.92rem;font-weight:700;margin-bottom:1.2rem;display:flex;align-items:center;gap:.5rem}
.step-num{background:var(--teal);color:#000;width:22px;height:22px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:.72rem;font-weight:800;flex-shrink:0}
.fgrid{display:grid;grid-template-columns:1fr 1fr;gap:.8rem}
.fg{display:flex;flex-direction:column;gap:.35rem}
.fg label{font-size:.75rem;font-weight:600;color:var(--muted)}
.fg input,.fg select{background:rgba(255,255,255,.06);border:1px solid var(--border);color:var(--text);padding:.7rem .9rem;border-radius:9px;font-size:.85rem;font-family:inherit;outline:none;width:100%}
.fg input:focus,.fg select:focus{border-color:var(--teal)}
.fg option{background:#1a2235}
.full{grid-column:1/-1}
/* SHIPPING SELECTOR */
.ship-opts{display:flex;flex-direction:column;gap:.7rem}
.ship-opt{display:flex;align-items:center;gap:.9rem;padding:.9rem 1rem;background:var(--glass);border:2px solid var(--border);border-radius:11px;cursor:pointer;transition:border-color .2s}
.ship-opt.selected{border-color:var(--teal);background:rgba(0,212,170,.05)}
.ship-opt input[type=radio]{accent-color:var(--teal);width:16px;height:16px}
.ship-info{flex:1}
.ship-name{font-weight:700;font-size:.88rem}
.ship-desc{font-size:.75rem;color:var(--muted);margin-top:.1rem}
.ship-price{font-weight:800;font-size:.92rem;color:var(--teal)}
/* STRIPE ELEMENT */
.stripe-box{background:rgba(255,255,255,.05);border:1px solid var(--border);border-radius:10px;padding:.9rem}
.stripe-box:focus-within{border-color:var(--teal)}
.card-row{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin-top:.8rem}
/* TRUST */
.trust-row{display:flex;gap:.8rem;flex-wrap:wrap;margin-top:.8rem}
.trust-badge{display:flex;align-items:center;gap:.35rem;font-size:.72rem;color:var(--muted)}
/* BTN */
.pay-btn{background:linear-gradient(135deg,var(--teal),#00b4d8);color:#000;border:none;padding:1rem;border-radius:13px;font-weight:800;font-size:1rem;cursor:pointer;width:100%;font-family:inherit;margin-top:.5rem;transition:opacity .2s}
.pay-btn:hover{opacity:.88}
.pay-btn:disabled{opacity:.5;cursor:not-allowed}
/* SUCCESS */
.success-screen{display:none;text-align:center;padding:4rem 2rem;max-width:520px;margin:0 auto}
.success-screen.show{display:block}
.layout.hide{display:none}
.success-ico{font-size:5rem;margin-bottom:1.5rem}
.success-screen h2{font-size:1.8rem;font-weight:900;margin-bottom:.8rem}
.success-screen p{color:var(--muted);line-height:1.7;margin-bottom:2rem}
.track-box{background:var(--glass);border:1px solid var(--border);border-radius:14px;padding:1.5rem;text-align:left;margin-bottom:1.5rem}
.track-row{display:flex;justify-content:space-between;font-size:.85rem;padding:.4rem 0}
.track-row span:last-child{font-weight:700;color:var(--teal)}
.btn-link{color:var(--teal);background:none;border:1px solid rgba(0,212,170,.3);padding:.7rem 1.5rem;border-radius:9px;font-family:inherit;font-weight:700;font-size:.88rem;cursor:pointer;text-decoration:none;display:inline-block;margin:.4rem}
@media(max-width:768px){.layout{grid-template-columns:1fr}.summary{position:static}.fgrid{grid-template-columns:1fr}}
</style></head>
<body>
<div class="topbar">🔒 Pago 100% Seguro — SSL Encriptado · Powered by Stripe</div>
<nav>
  <a href="storefront.html" class="logo">⚡ AutoPartes Caribe</a>
  <div class="secure">🔒 Checkout Seguro</div>
</nav>
<div class="breadcrumb"><a href="storefront.html">Tienda</a> › <a href="product.html">Motor Toyota Corolla 2018</a> › <strong>Checkout</strong></div>

<!-- SUCCESS SCREEN -->
<div class="success-screen" id="success">
  <div class="success-ico">✅</div>
  <h2>¡Orden Confirmada!</h2>
  <p>Tu orden <strong style="color:var(--teal)">#ORD-1042</strong> ha sido procesada exitosamente.<br>
  Recibirás actualizaciones de tracking por WhatsApp y email.</p>
  <div class="track-box">
    <div class="track-row"><span>Numero de orden</span><span>#ORD-1042</span></div>
    <div class="track-row"><span>Pieza</span><span>Motor Toyota Corolla 2018</span></div>
    <div class="track-row"><span>Destino</span><span>Santo Domingo, RD</span></div>
    <div class="track-row"><span>Metodo</span><span>Maritimo LTL via Miami</span></div>
    <div class="track-row"><span>Tiempo estimado</span><span>12-16 dias habiles</span></div>
    <div class="track-row"><span>Pago</span><span style="color:#22c55e">$2,050 — Aprobado</span></div>
  </div>
  <a href="https://wa.me/18091234567?text=Hola%2C%20mi%20orden%20es%20%23ORD-1042" class="btn-link" target="_blank">💬 Seguir por WhatsApp</a>
  <a href="storefront.html" class="btn-link">← Seguir comprando</a>
</div>

<div class="layout" id="checkout-layout">
  <div class="form-section">

    <!-- STEP 1 CONTACT -->
    <div class="form-card">
      <h3><span class="step-num">1</span> Informacion de Contacto</h3>
      <div class="fgrid">
        <div class="fg"><label>Nombre</label><input id="fn" type="text" placeholder="Carlos"></div>
        <div class="fg"><label>Apellido</label><input id="ln" type="text" placeholder="Martinez"></div>
        <div class="fg full"><label>Email</label><input id="em" type="email" placeholder="carlos@email.com"></div>
        <div class="fg full"><label>WhatsApp / Telefono</label><input id="ph" type="tel" placeholder="+1 809 000 0000"></div>
      </div>
    </div>

    <!-- STEP 2 SHIPPING -->
    <div class="form-card">
      <h3><span class="step-num">2</span> Direccion de Envio (HUB Miami)</h3>
      <p style="font-size:.78rem;color:var(--muted);margin-bottom:1rem">Tu pieza llega al HUB de Miami. Ingresa el nombre de tu freight forwarder o courier en RD/PR/Jamaica/Trinidad para coordinar el envio final.</p>
      <div class="fgrid">
        <div class="fg full"><label>Freight Forwarder / Courier</label>
          <select id="carrier">
            <option value="">-- Selecciona tu courier --</option>
            <option value="bm_cargo">BM Cargo (RD)</option>
            <option value="aeropaq">Aeropaq (RD/PR)</option>
            <option value="cps">CPS Cargo (RD)</option>
            <option value="cargo_air">Cargo Air (Jamaica)</option>
            <option value="seaboard">Seaboard (Trinidad)</option>
            <option value="otro">Otro / Tengo mi propio courier</option>
          </select>
        </div>
        <div class="fg full"><label>Pais de Destino</label>
          <select id="country" onchange="updateShipping()">
            <option value="">-- Selecciona --</option>
            <option value="RD">🇩🇴 Republica Dominicana</option>
            <option value="PR">🇵🇷 Puerto Rico</option>
            <option value="JM">🇯🇲 Jamaica</option>
            <option value="TT">🇹🇹 Trinidad y Tobago</option>
          </select>
        </div>
        <div class="fg"><label>Ciudad / Provincia</label><input id="city" type="text" placeholder="Santo Domingo"></div>
        <div class="fg"><label>Telefono en destino</label><input id="phone2" type="tel" placeholder="+1 809 000 0000"></div>
      </div>
    </div>

    <!-- STEP 3 SHIP METHOD -->
    <div class="form-card">
      <h3><span class="step-num">3</span> Metodo de Envio</h3>
      <div class="ship-opts">
        <label class="ship-opt selected" id="opt-ltl">
          <input type="radio" name="ship" value="ltl" checked onchange="selectShip(this)">
          <div class="ship-info">
            <div class="ship-name">🚢 Maritimo LTL — Recomendado para motores</div>
            <div class="ship-desc">Miami HUB → Caribe en 8-12 dias. Pallet asegurado.</div>
          </div>
          <div class="ship-price" id="price-ltl">$165</div>
        </label>
        <label class="ship-opt" id="opt-air">
          <input type="radio" name="ship" value="air" onchange="selectShip(this)">
          <div class="ship-info">
            <div class="ship-name">✈️ Aereo — Solo piezas hasta 50 lbs</div>
            <div class="ship-desc">3-5 dias. No disponible para motores/transmisiones.</div>
          </div>
          <div class="ship-price">$85</div>
        </label>
      </div>
    </div>

    <!-- STEP 4 PAYMENT -->
    <div class="form-card">
      <h3><span class="step-num">4</span> Informacion de Pago</h3>
      <div class="fg"><label>Nombre en la tarjeta</label><input id="cn" type="text" placeholder="CARLOS MARTINEZ"></div>
      <div style="margin-top:.8rem">
        <div class="fg"><label>Numero de tarjeta</label>
          <div class="stripe-box" id="card-number-element"></div>
        </div>
        <div class="card-row">
          <div class="fg"><label>Fecha de vencimiento</label>
            <div class="stripe-box" id="card-expiry-element"></div>
          </div>
          <div class="fg"><label>CVV</label>
            <div class="stripe-box" id="card-cvc-element"></div>
          </div>
        </div>
      </div>
      <div class="trust-row">
        <div class="trust-badge">🔒 SSL 256-bit</div>
        <div class="trust-badge">💳 Visa / MC / Amex</div>
        <div class="trust-badge">✓ Stripe PCI DSS</div>
        <div class="trust-badge">🔄 30 dias devolucion</div>
      </div>
      <div id="pay-error" style="color:#f87171;font-size:.82rem;margin-top:.7rem;display:none"></div>
      <button class="pay-btn" id="pay-btn" onclick="pay()">
        🔒 Pagar $<span id="total-display">2,050</span> — Ordenar Ahora
      </button>
      <p style="text-align:center;font-size:.72rem;color:var(--muted);margin-top:.7rem">
        Al hacer clic aceptas nuestros <a href="#" style="color:var(--teal)">Terminos de Servicio</a>. Core charge de $200 incluido y reembolsable.
      </p>
    </div>
  </div>

  <!-- ORDER SUMMARY -->
  <div class="summary">
    <h2>Resumen de Orden</h2>
    <div class="order-item">
      <div class="item-img">🔧</div>
      <div class="item-info">
        <div class="item-name">Motor Toyota Corolla 2018 1.8L OEM</div>
        <div class="item-meta">Grado A · 78,000 millas · LKQ Certificado</div>
        <div class="item-meta" style="margin-top:.2rem">SKU: APC-ENG-TOY-COR18-A</div>
      </div>
      <div class="item-price">$1,850</div>
    </div>
    <div class="totals">
      <div class="total-row"><span>Subtotal pieza</span><span>$1,850.00</span></div>
      <div class="total-row"><span>Core charge (reembolsable)</span><span>$200.00</span></div>
      <div class="total-row" id="ship-line"><span>Envio LTL Miami→Caribe</span><span>$165.00</span></div>
      <div class="total-row"><span>Seguro de carga</span><span>Incluido</span></div>
      <div class="total-row big"><span>Total</span><span id="total-amt">$2,215.00</span></div>
    </div>
    <div class="core-note">
      💡 <strong>Core Charge $200:</strong> Deposito reembolsable. Devuelve tu motor viejo en 30 dias y recuperas $200.
    </div>
    <div style="margin-top:1.5rem;font-size:.8rem;color:var(--muted);line-height:1.8">
      <div>✅ Garantia de ajuste 100%</div>
      <div>🚚 LKQ despacha same-day (antes 3pm EST)</div>
      <div>📍 Tracking WhatsApp en cada etapa</div>
      <div>🔄 30 dias proteccion de compra</div>
    </div>
    <div style="margin-top:1.5rem;border-top:1px solid var(--border);padding-top:1rem;font-size:.78rem;color:var(--muted)">
      ¿Preguntas antes de pagar?<br>
      <a href="https://wa.me/18091234567" style="color:var(--teal);font-weight:700" target="_blank">💬 WhatsApp +1 809-123-4567</a>
    </div>
  </div>
</div>

<script>
var SHIP={ltl:{label:"Maritimo LTL Miami→Caribe",price:165},air:{label:"Aereo",price:85}};
var base=1850,core=200,shipPrice=165;

function updateShipping(){
  var c=document.getElementById("country").value;
  if(c==="PR"){shipPrice=0;document.getElementById("ship-line").innerHTML='<span>Envio Puerto Rico (sin aduana)</span><span>$0.00</span>';}
  else{shipPrice=165;document.getElementById("ship-line").innerHTML='<span>Envio LTL Miami→Caribe</span><span>$165.00</span>';}
  calcTotal();
}
function selectShip(r){
  document.querySelectorAll(".ship-opt").forEach(function(o){o.classList.remove("selected")});
  r.closest(".ship-opt").classList.add("selected");
  shipPrice=r.value==="air"?85:165;
  calcTotal();
}
function calcTotal(){
  var t=base+core+shipPrice;
  document.getElementById("total-amt").textContent="$"+t.toLocaleString("en-US",{minimumFractionDigits:2});
  document.getElementById("total-display").textContent=t.toLocaleString("en-US",{minimumFractionDigits:2});
}

// Stripe
var stripe,cardNumber,cardExpiry,cardCvc;
try{
  stripe=Stripe("pk_test_51PLACEHOLDER_REPLACE_WITH_REAL_KEY");
  var elements=stripe.elements({
    appearance:{theme:"night",variables:{colorPrimary:"#00d4aa",colorBackground:"#1a2235",colorText:"#e2e8f0",colorDanger:"#f87171",fontFamily:"Inter,sans-serif",borderRadius:"8px"}}
  });
  cardNumber=elements.create("cardNumber");
  cardExpiry=elements.create("cardExpiry");
  cardCvc=elements.create("cardCvc");
  cardNumber.mount("#card-number-element");
  cardExpiry.mount("#card-expiry-element");
  cardCvc.mount("#card-cvc-element");
}catch(e){
  // Stripe no disponible en modo demo
  ["card-number-element","card-expiry-element","card-cvc-element"].forEach(function(id){
    var el=document.getElementById(id);
    if(el)el.innerHTML='<input type="text" placeholder="'+(id.includes("number")?"4242 4242 4242 4242":id.includes("expiry")?"MM / YY":"CVV")+'" style="background:none;border:none;color:#e2e8f0;font-size:.85rem;font-family:Inter,sans-serif;outline:none;width:100%">';
  });
}

function pay(){
  var btn=document.getElementById("pay-btn");
  var fn=document.getElementById("fn").value;
  var em=document.getElementById("em").value;
  var ph=document.getElementById("ph").value;
  var country=document.getElementById("country").value;
  var carrier=document.getElementById("carrier").value;
  if(!fn||!em||!ph){showErr("Por favor completa nombre, email y telefono.");return;}
  if(!country){showErr("Selecciona tu pais de destino.");return;}
  if(!carrier){showErr("Selecciona tu courier en destino.");return;}
  btn.disabled=true;
  btn.textContent="Procesando pago...";
  // Demo: simular pago exitoso
  setTimeout(function(){
    document.getElementById("checkout-layout").classList.add("hide");
    document.getElementById("success").classList.add("show");
    window.scrollTo(0,0);
  },2200);
}
function showErr(msg){
  var el=document.getElementById("pay-error");
  el.textContent=msg;
  el.style.display="block";
}
</script>
</body></html>"""
with open("C:/Users/jorgi/OneDrive/Desktop/Emarket/dashboard/checkout.html","w",encoding="utf-8") as f:
    f.write(h)
print("OK",len(h))
