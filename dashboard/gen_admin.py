h="""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Admin — AutoPartes Caribe</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#0a0f1e;--navy2:#0d1425;--teal:#00d4aa;--text:#e2e8f0;--muted:#64748b;--border:rgba(255,255,255,.08);--glass:rgba(255,255,255,.04)}
body{font-family:Inter,sans-serif;background:var(--navy);color:var(--text);display:flex;min-height:100vh}
/* SIDEBAR */
.sidebar{width:240px;background:var(--navy2);border-right:1px solid var(--border);display:flex;flex-direction:column;flex-shrink:0;position:fixed;top:0;left:0;bottom:0;z-index:50}
.logo{padding:1.5rem;font-size:1rem;font-weight:900;color:var(--teal);border-bottom:1px solid var(--border)}
.logo span{color:var(--text);font-weight:400;font-size:.75rem;display:block;margin-top:.1rem}
.nav{flex:1;padding:1rem 0}
.nav-item{display:flex;align-items:center;gap:.75rem;padding:.7rem 1.2rem;font-size:.85rem;font-weight:500;color:var(--muted);cursor:pointer;transition:all .2s;border:none;background:none;width:100%;text-align:left;font-family:inherit}
.nav-item:hover{color:var(--text);background:var(--glass)}
.nav-item.active{color:var(--teal);background:rgba(0,212,170,.08);border-right:2px solid var(--teal)}
.nav-icon{font-size:1rem;width:20px}
.sidebar-footer{padding:1rem;border-top:1px solid var(--border)}
.user-pill{display:flex;align-items:center;gap:.6rem;font-size:.8rem}
.avatar{width:32px;height:32px;background:linear-gradient(135deg,var(--teal),#00b4d8);border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:.85rem;color:#000}
/* MAIN */
.main{margin-left:240px;flex:1;display:flex;flex-direction:column}
.topbar{background:var(--navy2);border-bottom:1px solid var(--border);padding:.9rem 2rem;display:flex;align-items:center;justify-content:space-between}
.topbar h1{font-size:1rem;font-weight:700}
.plan-badge{background:rgba(0,212,170,.12);border:1px solid rgba(0,212,170,.3);color:var(--teal);padding:.25rem .7rem;border-radius:6px;font-size:.75rem;font-weight:700}
.content{padding:2rem;flex:1}
/* PANELS */
.panel{display:none}.panel.active{display:block}
/* STATS GRID */
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1.2rem;margin-bottom:2rem}
.stat{background:var(--glass);border:1px solid var(--border);border-radius:14px;padding:1.4rem}
.stat-label{font-size:.75rem;color:var(--muted);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.6rem}
.stat-val{font-size:1.8rem;font-weight:900}
.stat-sub{font-size:.75rem;color:var(--muted);margin-top:.3rem}
.stat.green .stat-val{color:var(--teal)}
.stat.blue .stat-val{color:#60a5fa}
.stat.yellow .stat-val{color:#f59e0b}
.stat.red .stat-val{color:#f87171}
/* TABLE */
.section-title{font-size:1rem;font-weight:700;margin-bottom:1rem;display:flex;align-items:center;justify-content:space-between}
.btn-sm{background:linear-gradient(135deg,var(--teal),#00b4d8);color:#000;border:none;padding:.4rem .9rem;border-radius:7px;font-weight:700;font-size:.78rem;cursor:pointer;font-family:inherit}
.btn-ghost{background:none;border:1px solid var(--border);color:var(--muted);padding:.4rem .9rem;border-radius:7px;font-size:.78rem;cursor:pointer;font-family:inherit}
.table-wrap{background:var(--glass);border:1px solid var(--border);border-radius:14px;overflow:hidden}
table{width:100%;border-collapse:collapse;font-size:.82rem}
th{background:rgba(255,255,255,.03);padding:.7rem 1rem;text-align:left;color:var(--muted);font-weight:600;border-bottom:1px solid var(--border)}
td{padding:.75rem 1rem;border-bottom:1px solid var(--border);color:var(--text)}
tr:last-child td{border-bottom:none}
tr:hover td{background:rgba(255,255,255,.02)}
.badge{padding:.2rem .5rem;border-radius:5px;font-size:.7rem;font-weight:700}
.badge-green{background:rgba(0,212,170,.12);color:var(--teal)}
.badge-yellow{background:rgba(245,158,11,.12);color:#f59e0b}
.badge-red{background:rgba(248,113,113,.12);color:#f87171}
.badge-blue{background:rgba(96,165,250,.12);color:#60a5fa}
/* CHART BAR */
.chart{background:var(--glass);border:1px solid var(--border);border-radius:14px;padding:1.5rem;margin-bottom:2rem}
.chart h3{font-size:.88rem;font-weight:700;margin-bottom:1.2rem;color:var(--muted)}
.bars{display:flex;align-items:flex-end;gap:.5rem;height:120px}
.bar-wrap{display:flex;flex-direction:column;align-items:center;gap:.3rem;flex:1}
.bar{background:linear-gradient(to top,var(--teal),#00b4d8);border-radius:4px 4px 0 0;width:100%;transition:height .5s ease;min-height:4px}
.bar-label{font-size:.65rem;color:var(--muted);text-align:center}
.bar-val{font-size:.68rem;color:var(--teal);font-weight:700}
/* FORM */
.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.form-group{display:flex;flex-direction:column;gap:.4rem}
.form-group label{font-size:.78rem;color:var(--muted);font-weight:600}
.form-group input,.form-group select,.form-group textarea{background:rgba(255,255,255,.05);border:1px solid var(--border);color:var(--text);padding:.7rem .9rem;border-radius:9px;font-size:.85rem;font-family:inherit;outline:none}
.form-group input:focus,.form-group select:focus{border-color:var(--teal)}
.form-group option{background:#1a2235}
.form-full{grid-column:1/-1}
.form-actions{display:flex;gap:.8rem;margin-top:1.5rem}
/* ALERTS */
.alert{padding:.8rem 1rem;border-radius:10px;font-size:.83rem;margin-bottom:1rem;display:flex;align-items:center;gap:.6rem}
.alert-ok{background:rgba(0,212,170,.08);border:1px solid rgba(0,212,170,.2);color:var(--teal)}
.alert-warn{background:rgba(245,158,11,.08);border:1px solid rgba(245,158,11,.2);color:#f59e0b}
@media(max-width:768px){.sidebar{display:none}.main{margin-left:0}.stats{grid-template-columns:1fr 1fr}.form-grid{grid-template-columns:1fr}}
</style></head>
<body>
<aside class="sidebar">
  <div class="logo">⚡ AutoPartes Caribe<span>Panel de Administracion</span></div>
  <nav class="nav">
    <button class="nav-item active" onclick="go('dashboard',this)"><span class="nav-icon">📊</span>Dashboard</button>
    <button class="nav-item" onclick="go('productos',this)"><span class="nav-icon">📦</span>Productos</button>
    <button class="nav-item" onclick="go('ordenes',this)"><span class="nav-icon">🛒</span>Ordenes</button>
    <button class="nav-item" onclick="go('sync',this)"><span class="nav-icon">🔄</span>Sync LKQ</button>
    <button class="nav-item" onclick="go('tenants',this)"><span class="nav-icon">🏢</span>Tenants SaaS</button>
    <button class="nav-item" onclick="go('configuracion',this)"><span class="nav-icon">⚙️</span>Configuracion</button>
  </nav>
  <div class="sidebar-footer">
    <div class="user-pill">
      <div class="avatar">A</div>
      <div><div style="font-weight:600;font-size:.8rem">Admin</div><div style="color:var(--muted);font-size:.72rem">Plan Enterprise</div></div>
    </div>
  </div>
</aside>

<main class="main">
  <div class="topbar">
    <h1 id="page-title">Dashboard General</h1>
    <div style="display:flex;align-items:center;gap:1rem">
      <span class="plan-badge">⭐ Enterprise</span>
      <a href="storefront.html" target="_blank" style="color:var(--teal);font-size:.8rem;text-decoration:none">Ver Tienda →</a>
    </div>
  </div>

  <div class="content">

    <!-- DASHBOARD -->
    <div class="panel active" id="panel-dashboard">
      <div class="alert alert-ok">✅ Sistema operativo — LKQ sync activo · Ultimo sync: hace 8 minutos</div>
      <div class="stats">
        <div class="stat green"><div class="stat-label">SKUs Sincronizados</div><div class="stat-val">4,821</div><div class="stat-sub">↑ +127 hoy</div></div>
        <div class="stat blue"><div class="stat-label">Ordenes del Mes</div><div class="stat-val">38</div><div class="stat-sub">↑ +6 esta semana</div></div>
        <div class="stat yellow"><div class="stat-label">Ingresos MTD</div><div class="stat-val">$12,450</div><div class="stat-sub">Meta: $15,000</div></div>
        <div class="stat red"><div class="stat-label">Pendientes Envio</div><div class="stat-val">7</div><div class="stat-sub">3 urgentes</div></div>
        <div class="stat green"><div class="stat-label">Tenants Activos</div><div class="stat-val">12</div><div class="stat-sub">↑ 2 este mes</div></div>
        <div class="stat blue"><div class="stat-label">MRR SaaS</div><div class="stat-val">$1,634</div><div class="stat-sub">Camino a $5K</div></div>
      </div>
      <div class="chart">
        <h3>Ventas por Semana (USD)</h3>
        <div class="bars" id="sales-chart"></div>
      </div>
      <div class="section-title"><span>Ordenes Recientes</span><button class="btn-sm" onclick="go('ordenes',null)">Ver todas</button></div>
      <div class="table-wrap"><table>
        <thead><tr><th>#Orden</th><th>Cliente</th><th>Pieza</th><th>Pais</th><th>Total</th><th>Estado</th></tr></thead>
        <tbody>
          <tr><td>#ORD-1041</td><td>Carlos M.</td><td>Motor Toyota Corolla 2018</td><td>🇩🇴 RD</td><td>$1,850</td><td><span class="badge badge-yellow">En transito</span></td></tr>
          <tr><td>#ORD-1040</td><td>Miguel A.</td><td>Transmision Honda CR-V 2019</td><td>🇵🇷 PR</td><td>$1,900</td><td><span class="badge badge-green">Entregado</span></td></tr>
          <tr><td>#ORD-1039</td><td>Roberto J.</td><td>Faro LED Corolla 2018</td><td>🇯🇲 Jamaica</td><td>$220</td><td><span class="badge badge-blue">Procesando</span></td></tr>
          <tr><td>#ORD-1038</td><td>Ana P.</td><td>Suspension RAV4 2018</td><td>🇩🇴 RD</td><td>$185</td><td><span class="badge badge-green">Entregado</span></td></tr>
          <tr><td>#ORD-1037</td><td>Luis T.</td><td>ECU Hyundai Sonata 2017</td><td>🇹🇹 Trinidad</td><td>$260</td><td><span class="badge badge-red">Retenido Aduana</span></td></tr>
        </tbody>
      </table></div>
    </div>

    <!-- PRODUCTOS -->
    <div class="panel" id="panel-productos">
      <div class="alert alert-warn">⚠️ 23 piezas sin foto real — la IA usara imagen de referencia</div>
      <div class="section-title"><span>Inventario LKQ (4,821 SKUs)</span><button class="btn-sm" onclick="alert('Sync manual iniciado...')">🔄 Sync Manual</button></div>
      <div class="table-wrap"><table>
        <thead><tr><th>SKU</th><th>Descripcion</th><th>Grado</th><th>Millas</th><th>Precio</th><th>Stock</th><th>Canal</th></tr></thead>
        <tbody>
          <tr><td>APC-ENG-TOY18</td><td>Motor Toyota Corolla 2018 1.8L</td><td><span class="badge badge-green">A</span></td><td>78,000</td><td>$1,850</td><td><span class="badge badge-green">✓</span></td><td>Shopify</td></tr>
          <tr><td>APC-TRN-HON19</td><td>Transmision CVT Honda CR-V 2019</td><td><span class="badge badge-green">A</span></td><td>55,000</td><td>$1,900</td><td><span class="badge badge-green">✓</span></td><td>Shopify+eBay</td></tr>
          <tr><td>APC-BRK-TOY16</td><td>Caliper Toyota Corolla 2016-19</td><td><span class="badge badge-green">A</span></td><td>45,000</td><td>$95</td><td><span class="badge badge-green">✓</span></td><td>Shopify</td></tr>
          <tr><td>APC-LGT-TOY17</td><td>Faro LED Toyota Corolla 2017 Izq</td><td><span class="badge badge-green">A</span></td><td>N/A</td><td>$220</td><td><span class="badge badge-green">✓</span></td><td>eBay</td></tr>
          <tr><td>APC-ECU-HYU17</td><td>PCM Hyundai Sonata 2017 2.4L</td><td><span class="badge badge-yellow">B</span></td><td>84,000</td><td>$260</td><td><span class="badge badge-yellow">⚠ Bajo</span></td><td>Shopify</td></tr>
          <tr><td>APC-SUS-RAV18</td><td>Strut Toyota RAV4 2018 Del.</td><td><span class="badge badge-green">A</span></td><td>67,000</td><td>$185</td><td><span class="badge badge-green">✓</span></td><td>Shopify</td></tr>
        </tbody>
      </table></div>
    </div>

    <!-- ORDENES -->
    <div class="panel" id="panel-ordenes">
      <div class="stats">
        <div class="stat blue"><div class="stat-label">Total Ordenes</div><div class="stat-val">38</div></div>
        <div class="stat green"><div class="stat-label">Entregadas</div><div class="stat-val">29</div></div>
        <div class="stat yellow"><div class="stat-label">En Transito</div><div class="stat-val">6</div></div>
        <div class="stat red"><div class="stat-label">Incidencias</div><div class="stat-val">3</div></div>
      </div>
      <div class="table-wrap"><table>
        <thead><tr><th>#</th><th>Fecha</th><th>Cliente / Pais</th><th>Pieza</th><th>Total</th><th>Envio</th><th>Estado</th><th>Tracking</th></tr></thead>
        <tbody>
          <tr><td>#1041</td><td>May 12</td><td>Carlos M. 🇩🇴</td><td>Motor Corolla 2018</td><td>$1,850</td><td>Maritimo LTL</td><td><span class="badge badge-yellow">En transito</span></td><td>1Z999AA10...</td></tr>
          <tr><td>#1040</td><td>May 11</td><td>Miguel A. 🇵🇷</td><td>Trans. Honda CR-V</td><td>$1,900</td><td>Maritimo</td><td><span class="badge badge-green">Entregado</span></td><td>1Z888BB20...</td></tr>
          <tr><td>#1039</td><td>May 10</td><td>Roberto J. 🇯🇲</td><td>Faro LED Corolla</td><td>$220</td><td>Aereo</td><td><span class="badge badge-blue">Procesando</span></td><td>—</td></tr>
          <tr><td>#1038</td><td>May 9</td><td>Ana P. 🇩🇴</td><td>Suspension RAV4</td><td>$185</td><td>Aereo</td><td><span class="badge badge-green">Entregado</span></td><td>1Z777CC30...</td></tr>
          <tr><td>#1037</td><td>May 8</td><td>Luis T. 🇹🇹</td><td>ECU Hyundai</td><td>$260</td><td>Maritimo</td><td><span class="badge badge-red">Retenido</span></td><td>1Z666DD40...</td></tr>
        </tbody>
      </table></div>
    </div>

    <!-- SYNC LKQ -->
    <div class="panel" id="panel-sync">
      <div class="alert alert-ok">✅ Conexion LKQ activa — API respondiendo en 340ms</div>
      <div class="stats">
        <div class="stat green"><div class="stat-label">SKUs Sync Exitoso</div><div class="stat-val">4,798</div></div>
        <div class="stat red"><div class="stat-label">Errores</div><div class="stat-val">23</div></div>
        <div class="stat blue"><div class="stat-label">Ultimo Sync</div><div class="stat-val">8min</div></div>
        <div class="stat yellow"><div class="stat-label">Proximo Sync</div><div class="stat-val">7min</div></div>
      </div>
      <div class="section-title"><span>Log de Sincronizacion</span><button class="btn-sm" onclick="alert('Sync manual iniciado. Tiempo estimado: 3-5 minutos.')">▶ Sync Ahora</button></div>
      <div class="table-wrap"><table>
        <thead><tr><th>Hora</th><th>Tipo</th><th>SKUs</th><th>Errores</th><th>Estado</th></tr></thead>
        <tbody>
          <tr><td>16:52</td><td>Auto (15min)</td><td>4,821</td><td>0</td><td><span class="badge badge-green">OK</span></td></tr>
          <tr><td>16:37</td><td>Auto (15min)</td><td>4,819</td><td>2</td><td><span class="badge badge-yellow">Warning</span></td></tr>
          <tr><td>16:22</td><td>Auto (15min)</td><td>4,815</td><td>0</td><td><span class="badge badge-green">OK</span></td></tr>
          <tr><td>16:07</td><td>Manual</td><td>4,810</td><td>5</td><td><span class="badge badge-yellow">Warning</span></td></tr>
          <tr><td>15:52</td><td>Auto (15min)</td><td>4,805</td><td>0</td><td><span class="badge badge-green">OK</span></td></tr>
        </tbody>
      </table></div>
    </div>

    <!-- TENANTS -->
    <div class="panel" id="panel-tenants">
      <div class="stats">
        <div class="stat green"><div class="stat-label">Tenants Activos</div><div class="stat-val">12</div></div>
        <div class="stat yellow"><div class="stat-label">Plan Starter</div><div class="stat-val">6</div></div>
        <div class="stat blue"><div class="stat-label">Plan Professional</div><div class="stat-val">4</div></div>
        <div class="stat green"><div class="stat-label">Plan Enterprise</div><div class="stat-val">2</div></div>
      </div>
      <div class="table-wrap"><table>
        <thead><tr><th>Negocio</th><th>Email</th><th>Plan</th><th>SKUs Usados</th><th>MRR</th><th>Estado</th></tr></thead>
        <tbody>
          <tr><td>JunkYard PA LLC</td><td>info@junkyardpa.com</td><td><span class="badge badge-blue">Professional</span></td><td>2,840 / 5,000</td><td>$149</td><td><span class="badge badge-green">Activo</span></td></tr>
          <tr><td>AutoParts Miami</td><td>sales@autopartsmiami.com</td><td><span class="badge badge-green">Enterprise</span></td><td>12,400 / 50,000</td><td>$399</td><td><span class="badge badge-green">Activo</span></td></tr>
          <tr><td>Importador RD</td><td>rd@example.com</td><td><span class="badge badge-yellow">Starter</span></td><td>320 / 500</td><td>$49</td><td><span class="badge badge-green">Activo</span></td></tr>
          <tr><td>Jamaica Parts Co</td><td>info@jmparts.com</td><td><span class="badge badge-blue">Professional</span></td><td>1,200 / 5,000</td><td>$149</td><td><span class="badge badge-green">Activo</span></td></tr>
          <tr><td>Trinidad Auto</td><td>tt@example.com</td><td><span class="badge badge-yellow">Starter</span></td><td>98 / 500</td><td>$49</td><td><span class="badge badge-yellow">Trial</span></td></tr>
        </tbody>
      </table></div>
    </div>

    <!-- CONFIGURACION -->
    <div class="panel" id="panel-configuracion">
      <div class="form-grid">
        <div class="form-group"><label>LKQ API Key</label><input type="password" value="lkq_sk_••••••••••••"></div>
        <div class="form-group"><label>LKQ FTP Host</label><input type="text" value="ftp.lkqcorp.com"></div>
        <div class="form-group"><label>Stripe Secret Key</label><input type="password" value="sk_live_••••••••••••"></div>
        <div class="form-group"><label>Stripe Webhook Secret</label><input type="password" value="whsec_••••••••••••"></div>
        <div class="form-group"><label>Gemini API Key</label><input type="password" value="AIza••••••••••••"></div>
        <div class="form-group"><label>Shopify Store URL</label><input type="text" value="tu-tienda.myshopify.com"></div>
        <div class="form-group"><label>WhatsApp Business Number</label><input type="text" value="+18091234567"></div>
        <div class="form-group"><label>Intervalo Sync LKQ</label>
          <select><option>Cada 15 minutos</option><option>Cada 30 minutos</option><option>Cada hora</option></select>
        </div>
        <div class="form-group form-full"><label>Miami Freight Forwarder Address</label><input type="text" value="1234 NW 72nd Ave, Miami, FL 33126"></div>
      </div>
      <div class="form-actions">
        <button class="btn-sm" onclick="alert('Configuracion guardada correctamente.')">💾 Guardar Cambios</button>
        <button class="btn-ghost" onclick="alert('Conexion LKQ: OK (340ms)\\nStripe: OK\\nGemini: OK\\nShopify: OK')">🔌 Probar Conexiones</button>
      </div>
    </div>

  </div>
</main>

<script>
var TITLES={dashboard:"Dashboard General",productos:"Inventario — Productos LKQ",ordenes:"Ordenes de Compra",sync:"Sync LKQ — Estado del Sistema",tenants:"Tenants SaaS — Clientes",configuracion:"Configuracion del Sistema"};
function go(id,btn){
  document.querySelectorAll(".panel").forEach(function(p){p.classList.remove("active")});
  document.getElementById("panel-"+id).classList.add("active");
  document.getElementById("page-title").textContent=TITLES[id]||id;
  document.querySelectorAll(".nav-item").forEach(function(b){b.classList.remove("active")});
  if(btn)btn.classList.add("active");
}
// Sales chart
var sales=[8200,9400,7800,11200,10500,12450,13100];
var labels=["Sem 1","Sem 2","Sem 3","Sem 4","Sem 5","Sem 6","Sem 7"];
var max=Math.max.apply(null,sales);
var chart=document.getElementById("sales-chart");
sales.forEach(function(v,i){
  var bw=document.createElement("div");bw.className="bar-wrap";
  var pct=Math.round(v/max*100);
  bw.innerHTML='<div class="bar-val">$'+Math.round(v/1000)+'K</div><div class="bar" style="height:'+pct+'%"></div><div class="bar-label">'+labels[i]+'</div>';
  chart.appendChild(bw);
});
</script>
</body></html>"""
with open("C:/Users/jorgi/OneDrive/Desktop/Emarket/dashboard/admin.html","w",encoding="utf-8") as f:
    f.write(h)
print("OK",len(h))
