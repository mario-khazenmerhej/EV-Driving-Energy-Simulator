import streamlit as st
import physics as ph

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EV Driving & Energy Simulator",
    page_icon="⚡",
    layout="wide"
)

# ==========================================
# PYTHON PHYSICS MODEL
# ==========================================

st.html("<style>.stMainBlockContainer{max-width:1540px;padding:3.8rem 2.5% 1rem}</style>")
model = {
    "air": [
        ph.calculate_air_density(t)
        for t in range(-20, 51)
    ],

    "roll": [
        ph.calculate_rolling_resistance(1, 1, i / 2)
        for i in range(-30, 31)
    ],

    "slope": [
        ph.calculate_slope_force(1, i / 2)
        for i in range(-30, 31)
    ],

    "drag": [
        ph.calculate_drag(1, 1, 1, v)
        for v in range(-100, 351)
    ],

    "velocity": [
        ph.calculate_mechanical_power(1, v)
        for v in range(251)
    ],

    "charge": [
        ph.calculate_energy(1, p)
        for p in range(101)
    ]
}

# ==========================================
# HTML - DASHBOARD STRUCTURE
# ==========================================

HTML = """
<div id="ev">

<header>
<div class="brand"><svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="12" fill="#aeedc8"/><path d="M22 5 10 23h9l-2 12 13-19h-10Z" fill="#0a2925"/></svg><div><h1>EV Driving &amp; Energy Simulator</h1><div class="intro">See how acceleration, braking and road conditions affect battery power and range.</div></div></div>
<div class="tools"><button id="motion">Pause</button><button id="reset">Reset all</button></div>
</header>
<nav role="tablist" aria-label="Simulation settings">
<button role="tab" id="tabCar" aria-controls="panelCar" aria-selected="true">Vehicle</button>
<button role="tab" id="tabRoad" aria-controls="panelRoad" aria-selected="false">Road &amp; weather</button>
<button role="tab" id="tabBattery" aria-controls="panelBattery" aria-selected="false">Battery</button>
<button role="tab" id="tabDrive" aria-controls="panelDrive" aria-selected="false">Drive lab</button></nav>
<div class="grid">
<aside>
<div id="speedControl"></div>
<div id="panelCar" role="tabpanel" aria-labelledby="tabCar">
<h3>Vehicle specifications</h3>
<div id="garage" role="group" aria-label="Vehicle model"></div>
<footer id="specNote"><span id="edition"></span> <a id="source" target="_blank" rel="noopener noreferrer">Specifications &#8599;</a></footer>
<div class="pair">

        <label>
            Capacity (kWh)
            <input type="number" id="capacity"
                   min="1" step="0.1" value="75">
        </label>

        <label>
            Mass (kg)
            <input type="number" id="mass"
                   min="1" step="1" value="1800">
        </label>

    </div>

    <div id="charge"></div>

    
<div id="advanced"></div>
<footer>Rated voltage approximates open-circuit voltage. Tyres, internal resistance and efficiencies are simulation assumptions. Body illustrations are approximate.</footer>
</div>
<div id="panelRoad" role="tabpanel" aria-labelledby="tabRoad" hidden>
<h3>Road &amp; weather</h3>
<div class="directions presets"><button id="flat">Flat</button><button id="climb">Climb</button><button id="cold">Winter</button></div>
<div class="skyTools">
<label class="ac">Laptop time<input type="checkbox" id="clockOn" checked></label>
<select id="period" aria-label="Sky preview"><option value="auto">Local clock</option><option value="dawn">Sunrise</option><option value="day">Day</option><option value="dusk">Sunset</option><option value="night">Night</option></select>
<div class="directions"><button id="here">Use location</button><button id="beirut">Beirut</button></div>
<label>Precipitation<select id="wx"><option value="off">Off</option><option value="auto">Live weather</option><option value="rain">Preview rain</option><option value="snow">Preview snow</option></select></label>
<footer id="report" role="status"></footer>
<footer>Use location sends rounded coordinates to <a href="https://open-meteo.com/" target="_blank" rel="noopener noreferrer">Open-Meteo</a> every 15 min while live. Weather affects visuals only.</footer></div>
<div id="drive"></div>

    <h3>Wind conditions</h3>

    <div id="windControls"></div>

    <div class="directions">

        <button id="head" aria-pressed="true">
            ← Headwind
        </button>

        <button id="tail" aria-pressed="false">
            Tailwind →
        </button>

    </div>

    <div class="windInfo" id="relativeAir"></div>

    <h3>Climate control</h3>

    <label class="ac">
        Air conditioning
        <input type="checkbox" id="ac">
    </label>

    <div id="intensity" hidden>

        <select id="acLevel" aria-label="AC intensity">
            <option>Low</option>
            <option selected>Medium</option>
            <option>High</option>
        </select>

    </div>

    
</div>
<div id="panelBattery" role="tabpanel" aria-labelledby="tabBattery" hidden>
<h3>Battery circuit</h3>
<div class="row"><span>Charge</span><strong id="chargeText"></strong></div>
<div id="cells" aria-hidden="true"></div>
<div id="batteryCharge"></div>
<div class="directions" id="packs">
        <button id="pack400">400 V</button><button id="pack800">800 V</button>
    </div>
    <div id="circuit"></div>
    <label class="ac">Include internal losses<input id="losses" type="checkbox" checked></label>
    
<div id="recovery"></div>
<footer>1,000 mΩ = 1 Ω. Switch off losses to compare against an ideal pack.</footer>
</div>
<div id="panelDrive" role="tabpanel" aria-labelledby="tabDrive" hidden>
<h3>Manual drive</h3>
<div id="manualHelp">Use the speed slider to set your target. Press Brake to slow to a stop, then Accelerate to resume.</div>
<div id="pedals"></div>
<label>Playback<select id="rate"><option value="1">Real time</option><option value="5">5×</option><option value="15">15×</option></select></label>
<div class="directions"><button class="primary" id="startTrip">Start drive</button><button id="restart">Rewind</button></div>
<div class="directions" id="manualButtons"><button id="go">Accelerate</button><button id="brake">Brake</button></div>
<footer>Drive lab uses your vehicle, initial charge, wind, temperature and AC. Manual mode uses your selected slope. Returning to another tab pauses the trip. Changes to the setup restart it.</footer>
</div></aside>
<main>
<section class="hero">
<div class="land">
<div id="stars"></div><div class="sun"></div>
<svg class="mountains" viewBox="0 0 1000 230" preserveAspectRatio="none" aria-hidden="true">
<path fill="#b1e4ee" opacity=".24" d="M0 81L90 51 145 74 245 18 366 86 490 53 530 66 628 30 750 87 890 36 1000 77V230H0Z"/>
<path fill="#24485a" opacity=".8" d="M0 61L92 115 186 75 268 101 390 70 540 145 650 88 746 112 848 60 1000 114V230H0Z"/>
<path fill="#142f3c" d="M0 142Q250 83 440 149T1000 105V230H0Z"/>
</svg>
<div id="gusts" aria-hidden="true"></div>
<div class="track">
<div class="pines" aria-hidden="true"></div>
<div class="markers" aria-hidden="true"></div>
<div class="asphalt"></div><div class="road"></div><svg xmlns="http://www.w3.org/2000/svg" role="img"></svg></div>
<canvas id="precip" aria-hidden="true"></canvas><div id="skyLabel"></div><div class="estimate"><span id="estLabel">Estimated range</span><b id="range"></b><img id="autoLogo" alt=""></div>
<div class="conditions"><span id="weather"></span><span id="grade"></span><span id="windNote"></span></div>
</div>
<div class="status"><span id="compare"></span><button id="save">Set baseline</button><span id="delta" hidden></span></div>
</section>
<section class="metrics summary">
<div>Available energy<b id="energy"></b></div>
<div>Battery power<b id="power"></b></div>
<div>kWh / 100 km<b id="cons"></b></div>
<div>Most efficient<b id="peak"></b></div>
</section>
<div hidden><span id="now"></span><span id="nowRange"></span><span id="peakRange"></span></div>
<section class="plot" id="flow">
<div class="title"><h2>Power flow</h2><span id="flowState"></span></div>
<div id="chain"><div><div id="miniPack"></div>Battery<b id="flowPack"></b></div><span></span><div>Inverter</div><span></span><div>Motor</div><span></span><div>Wheels<b id="flowWheel"></b></div></div>
<div class="lossRow"><span id="auxW"></span><span id="motorW"></span><span id="heatW"></span></div>
</section>
<section id="trip" class="plot" hidden>
<div class="title"><h2 id="tripStatus">Ready</h2><span id="elapsed"></span></div>
<div class="metrics"><div>Distance<b id="travel"></b></div><div>Charge<b id="soc"></b></div><div>Net energy<b id="used"></b></div><div>Recovered<b id="recovered"></b></div></div>
<div id="liveStep"></div>
<footer>Speed targets assume sufficient traction and motor power within the circuit limit. Energy recovery is capped by available battery space.</footer>
</section>
<section id="forces"><div id="bars"></div></section>
    <section class="plot" id="rangePlot">

        <div class="title">

            <h2>Driving range vs speed</h2>

            <button id="optimal">Use efficient speed</button>
        </div>

        <canvas aria-label="Driving range against speed">
        </canvas>

        <div class="legend">

            <span>
                <i></i>
                Current speed
                <b id="red"></b>
            </span>

            <span>
                <i></i>
                Most efficient
                <b id="green"></b>
            </span>

        </div>

    </section>

    <section class="plot electrical" hidden>
        <h2>Inside the battery</h2>
        <div id="balance"></div>
        <div class="metrics">
            <div>Current<b id="amps"></b></div>
            <div>Terminal voltage<b id="terminal"></b></div>
            <div>Voltage drop<b id="drop"></b></div>
            <div>Heat loss<b id="heat"></b></div>
            <div>Efficiency<b id="efficiency"></b></div>
            <div>Load at terminals<b id="load"></b></div>
            <div>Ideal range<b id="ideal"></b></div>
            <div>Model power limit<b id="limit"></b></div>
        </div>
        <h3>400 V vs 800 V</h3>
        <div class="directions" id="modes">
          <button id="currentChart">Current</button>
          <button id="heatChart">Heat loss</button>
          <button id="effChart">Efficiency</button>
          <button id="kmChart">Range</button>
        </div>
        <div id="traces"></div>
        <div class="legend"><span style="color:#79cfff" id="low"></span><span style="color:#68efbb" id="high"></span></div>
        <footer>Same terminal demand and resistance for both packs. Negative current indicates charging.
        The power limit is theoretical. Temperature, charge acceptance and protective limits are not modeled.</footer>
    </section>
    <footer id="liveFooter">
        This model assumes constant ground speed and wind
        parallel to the road. Temperature affects air density.
        Air conditioning loads are estimates.
    </footer>

</main>

</div>
</div>
"""

# ==========================================
# CSS - DASHBOARD DESIGN
# ==========================================

CSS = """
.electrical{margin-top:16px}
.electrical .metrics{margin:12px 0 20px}
#balance{color:#9cdfef;margin-top:8px}
#traces svg{display:block;width:100%;font:13px system-ui}
#modes{flex-wrap:wrap}
#modes button{min-width:84px}

* {
    box-sizing: border-box;
}

#ev {
    font: 14px/1.45 system-ui, sans-serif;
    color: #c1cfe1;
    background: #0c1422;
    padding: 24px;
    border-radius: 21px;
    font-variant-numeric: tabular-nums;
    color-scheme: dark;
}

header, .title, .ac, .row,
.status, .legend, .legend span {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
}

header {
    margin-bottom: 24px;
    color: #9caec5;
}

h1, h2, h3 {
    margin: 0;
    color: #f6faff;
    font-weight: 620;
    letter-spacing: -0.03em;
}

h1 {
    font-size: 28px;
}

h2 {
    font-size: 18px;
}

h3 {
    font-size: 16px;
    margin-bottom: 14px;
}

.grid {
    display: grid;
    grid-template-columns: minmax(260px, 24%) minmax(0, 1fr);
    gap: 20px;
}

aside, .plot, .hero, .metrics {
    background: #121f31;
    border: 1px solid #26374d;
    border-radius: 16px;
}

aside {
    padding: 20px;
    align-self: start;
}

main {
    min-width: 0;
}

aside h3:not(:first-child), details {
    border-top: 1px solid #2b3a50;
    margin-top: 22px;
    padding-top: 18px;
}

.pair, .metrics {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    font-size: 13px;
}

input, select, button {
    font: inherit;
    color: #eff6ff;
}

input[type=number], select, button {
    background: #0d1828;
    border: 1px solid #34455b;
    border-radius: 8px;
    padding: 9px;
}

input[type=number], select {
    display: block;
    width: 100%;
    min-width: 0;
    margin-top: 6px;
    font-size: 16px;
}

button, summary {
    cursor: pointer;
}

button {
    font-size: 12px;
    padding: 7px 12px;
    transition: background 0.2s;
}

button:hover {
    background: #253953;
}

.row {
    margin: 17px 0 6px;
}

output {
    font-weight: 600;
    color: #e3f4ff;
}

input[type=range] {
    appearance: none;
    width: 100%;
    height: 24px;
    cursor: pointer;
    background: transparent;
    margin: 0;
    display: block;
    touch-action: pan-y;
    accent-color: #68cafc;
}

input[type=range]::-webkit-slider-runnable-track {
    background: linear-gradient(
        to right,
        var(--tone, #68cafc) var(--pct),
        #34455b var(--pct)
    );
    height: 5px;
    border-radius: 6px;
}

input[type=range]::-webkit-slider-thumb {
    appearance: none;
    width: 16px;
    height: 16px;
    background: white;
    border-radius: 100%;
    margin-top: -5.5px;
    box-shadow: 0 0 0 4px #80cfff28;
    transition: box-shadow 0.2s;
}

input[type=range]:active::-webkit-slider-thumb {
    box-shadow: 0 0 0 7px #80cfff46;
}

input[type=range]::-moz-range-track {
    height: 5px;
    background: #34455b;
    border-radius: 6px;
}

input[type=range]::-moz-range-progress {
    background: var(--tone, #68cafc);
    height: 5px;
}

.ac {
    margin-top: 15px;
}

input[type=checkbox] {
    appearance: none;
    background: #42546b;
    width: 40px;
    height: 22px;
    border-radius: 20px;
    cursor: pointer;
}

input[type=checkbox]:checked {
    background: #118c79;
}

input[type=checkbox]:before {
    content: '';
    display: block;
    background: white;
    border-radius: 100%;
    height: 16px;
    width: 16px;
    margin: 3px;
    transition: transform 0.2s;
}

input[type=checkbox]:checked:before {
    transform: translateX(18px);
}

.metrics {
    grid-template-columns: repeat(4, 1fr);
    padding: 16px 20px;
    color: #acbdd3;
}

.metrics b, .read b {
    display: block;
    font-size: clamp(18px, 1.65vw, 26px);
    color: white;
    letter-spacing: -0.03em;
    overflow-wrap: anywhere;
}

em {
    font-size: 13px;
    font-weight: 500;
    font-style: normal;
}

.hero {
    position: relative;
    isolation: isolate;
    margin: 15px 0;
    display: grid;
    grid-template-columns: 1fr 1.55fr 1fr;
    align-items: center;
    padding: 0 3%;
    overflow: hidden;
    background: radial-gradient(
        ellipse at 50% 55%,
        var(--sky, #174052),
        #101f32 75%
    );
}

.read {
    z-index: 1;
}

.read b {
    font-size: clamp(23px, 2.5vw, 38px);
}

.read small {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #ff8186;
    font-weight: 700;
}

.best {
    text-align: right;
}

.best small {
    color: #68f3ba;
}

.scene {
    height: 165px;
    position: relative;
    mask-image: linear-gradient(
        90deg,
        transparent,
        #000 12%,
        #000 88%,
        transparent
    );
}

.directions {
    display: flex;
    gap: 5px;
    margin: 8px 0 12px;
}

.directions button {
    flex: 1;
    padding: 8px 2px;
    font-size: 12px;
}

.directions button[aria-pressed=true] {
    background: #163f59;
    border-color: #66cfff;
    color: #d4f4ff;
}

.windInfo {
    color: #8dd7ff;
    font-size: 12px;
    padding: 9px;
    background: #0d1828;
    border-radius: 8px;
    text-align: center;
}

#gusts {
    position: absolute;
    inset: 0;
    overflow: hidden;
    pointer-events: none;
}

#gusts span {
    position: absolute;
    height: 2px;
    border-radius: 4px;
    background: linear-gradient(
        90deg,
        transparent,
        #ccf2ff
    );
    will-change: transform;
}

#windNote {
    position: absolute;
    bottom: 4px;
    width: 100%;
    text-align: center;
    color: #c9efff;
    font-size: 12px;
}

.track {
    position: absolute;
    width: 100%;
    top: 66%;
    will-change: transform;
}

.track svg {
    position: absolute;
    width: min(68%, 218px);
    bottom: -2px;
    left: 50%;
    transform: translateX(-50%);
}

.rim {
    transform-origin: center;
    transform-box: fill-box;
}

.road {
    position: absolute;
    width: 170%;
    left: -20%;
    border-top: 2px solid #c2e0ff99;
    height: 11px;
    background: repeating-linear-gradient(
        90deg,
        #e2eeff88 0 26px,
        transparent 26px 60px
    ) 0 6px / 100% 2px no-repeat;
}

.status {
    grid-column: 1/-1;
    border-top: 1px solid #ffffff24;
    font-size: 13px;
    padding: 10px 0;
    text-align: center;
}

#weather {
    font-weight: 700;
}

#compare {
    color: #e1f8f4;
}

.plot {
    padding: 14px 18px;
}

canvas {
    width: 100%;
    height: clamp(260px, 35vh, 400px);
    display: block;
    touch-action: pan-y;
}

.legend {
    justify-content: center;
    gap: 24px;
    flex-wrap: wrap;
    font-size: 13px;
}

.legend b {
    color: white;
}

i {
    width: 10px;
    height: 10px;
    background: #ff606b;
    border-radius: 100%;
}

.legend span + span i {
    background: #48e8aa;
    border-radius: 1px;
    transform: rotate(45deg);
}

footer {
    font-size: 12px;
    color: #a2b4cc;
    margin-top: 12px;
}

@media(max-width: 1000px) {

    .grid {
        grid-template-columns: 238px minmax(0, 1fr);
        gap: 12px;
    }

    aside, #ev {
        padding: 12px;
    }

    .metrics {
        grid-template-columns: 1fr 1fr;
    }

    .scene {
        height: 140px;
    }

    .legend {
        gap: 10px;
    }

}

@media(max-width: 780px) {

    .grid {
        display: block;
    }

    aside {
        margin-bottom: 12px;
    }

    .hero {
        grid-template-columns: 1fr 1fr;
        padding-top: 12px;
    }

    .scene {
        grid-row: 2;
        grid-column: 1/-1;
        height: 145px;
    }

    .status {
        font-size: 11px;
    }

    .plot {
        padding: 10px;
    }

    .legend {
        font-size: 12px;
    }

    header span {
        display: none;
    }

    h1 {
        font-size: 22px;
    }

}

 
[hidden]{display:none!important}
#ev{background:#0a131d;color:#b3c5d6;padding:20px;--green:#a3f0ca}
.brand,.tools,nav,.conditions{display:flex;gap:10px;align-items:center}
.brand h1{font-size:24px;margin:0}
.brand .intro{font-size:13px;line-height:1.4;color:#b4c7d5;margin-top:4px;max-width:60ch}
.brand svg{flex-shrink:0}
header{margin:0 0 17px}
nav{border-bottom:1px solid #283744;margin-bottom:18px;gap:6px}
nav button{font-size:14px;font-weight:600;color:#a1b2c3;padding:11px 20px;border:0;border-radius:9px 9px 0 0;background:transparent}
nav button[aria-selected=true]{background:#183233;color:var(--green);box-shadow:inset 0 -3px var(--green)}
.grid{grid-template-columns:minmax(278px,26%) minmax(0,1fr);gap:16px}
aside,.hero,.metrics,.plot,#forces{border:1px solid #273948;background:#101e2b;border-radius:16px}
aside{padding:18px}
#speedControl .row{margin-top:0}
#speedControl output{color:var(--green);font-size:20px}
#speedControl{border-bottom:1px solid #293b49;margin-bottom:16px;padding-bottom:12px}
#ev h3{margin:0 0 10px;border:0;padding:0}
.row{margin:12px 0 2px}
#panelRoad h3:not(:first-child){margin:14px 0 0}
input[type=range]{--tone:#83dbbb}
.hero{display:block;margin:0 0 12px;background:#101f2b;padding:0}
.land{height:218px;position:relative;overflow:hidden;background:linear-gradient(110deg,#091722e8,transparent 60%),linear-gradient(178deg,#122536,var(--sky) 86%)}
.sun{position:absolute;top:31%;right:22%;width:42px;height:42px;background:#ffefd5;border-radius:50%;box-shadow:0 0 42px #fff2cdbb}
.mountains{position:absolute;width:100%;height:83%;bottom:0}
.track{top:74%;width:100%;z-index:1}
.asphalt{position:absolute;background:#0b1722;inset:0 -20% auto;height:500px;border-top:3px solid #7c96a0}
/* A repeating 9 m lane marking and a slower tree line give depth. */
.road,.markers,.pines{position:absolute;will-change:transform;pointer-events:none}
.road{top:13px;left:-20%;width:calc(140% + var(--lane,420px));height:3px;border:0;
background:linear-gradient(90deg,#dce9f0b0 0 33.333%,transparent 33.333%) 0 0 / var(--lane,420px) 100% repeat-x}
.markers{bottom:0;left:-20%;width:calc(140% + var(--post,600px));height:27px;
background:linear-gradient(90deg,#ffbc68 0 5px,transparent 5px) 0 4px/var(--post,600px) 5px repeat-x,linear-gradient(90deg,#a2bacb 0 5px,transparent 5px) 0 0/var(--post,600px) 100% repeat-x}
.pines{left:-20%;bottom:-1px;width:calc(140% + 540px);height:57px;opacity:.82;
background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 540 57'%3E%3Cpath fill='%230f2932' d='M0 57V52L42 49L55 22L69 49L80 48L98 9L116 48L140 51L152 28L166 51L268 52L281 23L296 52L314 49L330 2L347 47L352 48L365 18L381 49L426 52L438 31L451 52L540 52V57Z'/%3E%3C/svg%3E") 0 0/540px 57px repeat-x}
.track svg{z-index:2}

.track svg{width:min(30%,242px)}
.estimate{position:absolute;top:16px;left:22px;color:#d3e3ee;font-size:13px;z-index:2;text-shadow:0 1px 8px #021322}
.estimate b{display:block;color:white;font-size:clamp(26px,3.5vw,48px);line-height:1.15;letter-spacing:-.045em}
#autoLogo{display:block;width:42px;height:42px;object-fit:contain;object-position:left center;margin-top:7px;background:transparent;filter:drop-shadow(0 2px 3px #03142488)}
#autoLogo[data-brand="byd"]{width:80px;height:28px}
#autoLogo[data-brand="nissan"]{filter:brightness(0) invert(1) drop-shadow(0 2px 3px #03142488)}
@media(max-width:780px){#autoLogo{width:34px;height:34px;margin-top:4px}#autoLogo[data-brand="byd"]{width:62px;height:24px}}
.estimate em{font-size:18px}
.estimate b{max-width:42vw}
.estimate b:not(:has(em)){font-size:20px}
.conditions{position:absolute;right:15px;top:15px;z-index:2;background:#071421d9;border-radius:10px;padding:7px 12px;font-size:12px}
#windNote{position:static;width:auto;white-space:nowrap}
.status{padding:9px 16px;flex-wrap:wrap;border-top:0}
#save{margin-left:auto}
#delta{color:var(--green)}
.summary{margin-bottom:12px;padding:13px 18px}
.summary b{font-size:21px}
#peak{color:var(--green)}
#forces{margin-bottom:12px;padding:13px 18px}
#bars{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
#bars div{font-size:12px}
#bars b{float:right;color:white}
#bars span{display:block;height:5px;background:#293e50;border-radius:6px;margin-top:7px;overflow:hidden}
#bars u{height:100%;display:block;background:var(--bar);border-radius:6px}
#cells{display:flex;gap:3px;padding:5px;height:39px;border:1px solid #53767b;border-radius:9px}
#cells span{flex:1;border-radius:3px;background:linear-gradient(to right,var(--fill) var(--charge),#24374a var(--charge))}
.electrical{margin-top:0}
.electrical .metrics{padding:12px}
#traces svg{max-height:265px}
canvas{height:clamp(210px,26vh,350px)}
#ev button:disabled{cursor:default;opacity:.5}
#ev button:focus-visible{outline:2px solid #adefcc;outline-offset:2px}
@media(max-width:1050px){
.summary{grid-template-columns:1fr 1fr}
.land{height:186px}
.conditions{top:auto;bottom:5px;right:8px}
#bars b{float:none;display:block}
}
@media(max-width:780px){
.grid{display:flex;flex-direction:column;gap:12px}
aside,main{width:100%;margin:0}
#ev{padding:10px}
nav button{font-size:12px;flex:1;padding:10px 3px}
header{flex-wrap:wrap;margin-bottom:10px}
.brand h1{font-size:19px}
.brand svg{width:29px}
.tools button{font-size:11px;padding:6px}
.track svg{width:min(43%,200px)}
.land{height:168px}
.summary b{font-size:17px}
#bars{gap:8px}
#forces{padding:10px}
#bars div{font-size:11px}
#bars b{display:block}
.status{padding:8px}
#ev h2{font-size:15px}
}
#ev a{color:#8cd8ff}
#garage{display:grid;gap:5px}
#garage button{display:flex;align-items:center;justify-content:space-between;gap:6px;text-align:left;padding:8px 10px;font-size:13px;border-left:4px solid var(--paint);border-radius:7px}
#garage small{white-space:nowrap;font-size:11px;opacity:.85}
#garage button[aria-pressed=true]{background:#1d413f;color:#baffdf;box-shadow:inset 0 0 0 1px #7ceaca77}
#specNote{margin:9px 0 15px;line-height:1.45}
#source{color:#8edaff}
.track svg{height:auto;bottom:0}
#ev .skyTools{padding:10px 12px;margin-top:12px;background:#0c1926;border-radius:10px}
.skyTools .ac{margin:0}
#ev .skyTools select,#rate{font-size:13px;padding:6px}
#report{color:#8de8cf}
#precip{position:absolute;inset:0;pointer-events:none;height:100%;width:100%;z-index:2}
#skyLabel{position:absolute;bottom:6px;left:14px;z-index:3;font-size:11px;color:white;background:#071726c7;border-radius:8px;padding:3px 8px}
.land[data-light="dawn"]{background:linear-gradient(112deg,#13263b95,transparent),linear-gradient(#41658e,#ffa68b 47%,#ffdb92 70%)}
.land[data-light="dusk"]{background:linear-gradient(110deg,#161730aa,transparent),linear-gradient(#37284f,#bd5264 37%,#ffad5d 62%)}
.land[data-light="night"]{background:linear-gradient(#070e25,#1d345c 63%,#595376)}
.land[data-light="night"] .mountains{filter:brightness(.56)}
.land[data-light="night"] .sun{top:18%;background:#ebf6ff;box-shadow:0 0 35px #b9daff99;width:28px;height:28px}
.land[data-light="night"] #stars{position:absolute;inset:0;background:radial-gradient(1px 1px at 15% 38%,white,transparent) 0 0/91px 64px,radial-gradient(1.3px 1.3px at 70% 25%,#f0faff,transparent) 0 0/123px 85px}
.land[data-light="night"] .track svg{filter:brightness(.88) drop-shadow(4px 0 7px #82cfff44)}
.land[data-light="dusk"] .sun,.land[data-light="dawn"] .sun{top:39%;background:#fff3b2;box-shadow:0 0 45px 12px #ffbf6380}
#flow,#trip{margin:0 0 12px;padding:14px 18px}
#flow{--signal:#80d4ff;--pace:1s}
#flow.recover{--signal:#83edb7}
#flow.idle{--signal:#98acbe}
#flowState,#liveStep{color:var(--signal,#a3f0ca);font-size:13px}
#chain,.lossRow{display:grid;align-items:center}
#chain{grid-template-columns:1.2fr 1fr 1fr 1fr 1fr 1fr 1.2fr;gap:6px;margin:12px 0;text-align:center;font-size:13px}
#chain b{display:block;color:white;font-size:12px}
#chain>span{height:3px;background:#2b455a;position:relative;overflow:hidden;border-radius:4px}
#chain>span:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,transparent,var(--signal));animation:travel var(--pace) linear infinite}
@keyframes travel{from{transform:translateX(-100%)}to{transform:translateX(100%)}}
#flow.reverse #chain>span:after,#flow.recover #miniPack:after{animation-direction:reverse;background:linear-gradient(90deg,var(--signal),transparent)}
#flow.idle #chain>span:after,#flow.idle #miniPack:after{display:none}
#ev.inTrip.waiting #chain>span:after,#ev.inTrip.waiting #miniPack:after,#ev.still #chain>span:after,#ev.still #miniPack:after{animation-play-state:paused}
#miniPack{position:relative;overflow:hidden;margin:0 auto 4px;width:55px;border-radius:4px;height:12px;border:1px solid #8aa4b5;background:linear-gradient(90deg,var(--signal) var(--soc),#233944 var(--soc))}
#miniPack:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,transparent,#ffffffcf);animation:travel 1.3s linear infinite}
.lossRow{grid-template-columns:repeat(3,1fr);color:#acc1d2;font-size:12px;gap:8px;padding-top:8px;border-top:1px solid #273744}
#heatW{color:#ffbb83;text-align:right}
#motorW{text-align:center}
#ev input:invalid{border-color:#ff8888}
#ev button.primary{background:#94edca;color:#0c2923;font-weight:700}
#trip .metrics{margin:10px 0;padding:12px}
#trip .metrics b{font-size:17px}
#brake{color:#ffb4a8}
#go{color:#99efcf}
@media(max-width:780px){
nav{gap:0;flex-wrap:wrap}
nav button{font-size:11px;white-space:nowrap}
#skyLabel{top:6px;bottom:auto;right:5px;left:auto;font-size:10px}
#ev #chain{font-size:10px;gap:3px}
#chain b,.lossRow{font-size:10px}
#flow,#trip{padding:11px 9px}
#ev #range{font-size:25px}
}
"""
 
 
# ==========================================
# JAVASCRIPT - INTERACTIVE DASHBOARD
# ==========================================

JS = r"""

export default function(component) {

    const root = component.parentElement;
    const model = component.data;

    const $ = selector => root.querySelector(selector);

    const idCache=new Map();
    const get=id=>{if(!idCache.has(id))idCache.set(id,$('#'+id));return idCache.get(id)};

    const write = (id, text) => {
        const element = get(id);

        if (element.innerHTML !== String(text)) {
            element.innerHTML = text;
        }
    };

    const canvas = $('#rangePlot canvas');
    const ctx = canvas.getContext('2d');

    const reduced = matchMedia(
        '(prefers-reduced-motion: reduce)'
    ).matches;

    let paused = reduced;
    let last = 0;
    let frame;
    let meters = 0;
    let pointer = null;
    let dirty = true;

    const target = {};
    const state = {};
    const controls = [];
    const inputs = {};

    const clamp = (v, a, b) =>
        Math.max(a, Math.min(b, v));

    const lerp = (a, b, t) =>
        a + (b - a) * t;

    // Interpolate between Python calculations.

    function sample(array, index) {

        index = clamp(index, 0, array.length - 1);

        return lerp(
            array[Math.floor(index)],
            array[Math.ceil(index)],
            index % 1
        );
    }

    // ======================================
    // SLIDER CREATION
    // ======================================

    function slider(
        group, id, name, min, max,
        step, value, unit, digits = 0
    ) {

        const label = document.createElement('label');

        label.innerHTML =
            '<div class="row">' +
            name +
            '<output></output></div>' +
            '<input type="range">';

        const input = label.querySelector('input');

        Object.assign(input, {
            min,
            max,
            step,
            defaultValue: String(value),
            value: String(value)
        });

        input.setAttribute('aria-label', name);
        inputs[id]=input;

        get(group).append(label);

        function update() {

            const v = Number(input.value);

            target[id] = v;

            label.querySelector('output').textContent =
                Number(v.toFixed(digits)) + unit;

            input.style.setProperty(
                '--pct',
                100 * (v - min) / (max - min) + '%'
            );

            if (id === 'temp') {
                input.style.setProperty(
                    '--tone',
                    color(v, 1)
                );
            }

            dirty = true;
        }

        input.oninput = update;

        controls.push(() => {
            input.value = value;
            update();
        });

        update();
    }

    // ======================================
    // TEMPERATURE COLORS
    // ======================================

    function color(t, a) {

        const stops = [
            [-20, 31, 100, 255],
            [5, 51, 179, 255],
            [20, 104, 214, 210],
            [32, 255, 155, 48],
            [50, 255, 55, 45]
        ];

        const j = clamp(
            stops.findIndex(s => s[0] >= t),
            1,
            4
        );

        const l = stops[j - 1];
        const r = stops[j];

        const rgb = [1, 2, 3].map(i =>
            Math.round(
                lerp(
                    l[i],
                    r[i],
                    (t - l[0]) / (r[0] - l[0])
                )
            )
        );

        return 'rgba(' + rgb.join(',') + ',' + a + ')';
    }

    // ======================================
    // VEHICLE INPUTS
    // ======================================

    slider(
        'charge', 'pct', 'Battery charge',
        0, 100, 1, 80, '%'
    );

    slider(
        'speedControl', 'speed', 'Speed',
        1, 250, 1, 50, ' km/h'
    );

    slider(
        'drive', 'temp', 'Outside temperature',
        -20, 50, 1, 20, ' °C'
    );

    slider(
        'drive', 'angle', 'Road inclination',
        -15, 15, 0.5, 0, '°', 1
    );

    // ======================================
    // WIND INPUTS
    // ======================================

    slider(
        'windControls', 'wind', 'Wind speed',
        0, 100, 1, 0, ' km/h'
    );

    function direction(sign) {

        target.direction = sign;

        get('head').setAttribute(
            'aria-pressed',
            String(sign === -1)
        );

        get('tail').setAttribute(
            'aria-pressed',
            String(sign === 1)
        );

        dirty = true;
    }

    get('head').onclick = () => direction(-1);
    get('tail').onclick = () => direction(1);

    controls.push(() => direction(-1));

    direction(-1);

    // ======================================
    // ADVANCED SETTINGS
    // ======================================

    slider(
        'advanced', 'cd', 'Drag coefficient',
        0.1, 1, 0.001, 0.23, '', 3
    );

    slider(
        'advanced', 'area', 'Frontal area',
        1, 6, 0.01, 2.3, ' m²', 2
    );

    slider(
        'advanced', 'rr', 'Rolling coefficient',
        0.001, 0.05, 0.001, 0.01, '', 3
    );

    slider(
        'advanced', 'eff', 'Drivetrain efficiency',
        60, 100, 1, 90, '%'
    );

    slider(
        'recovery', 'regen', 'Regenerative efficiency',
        0, 100, 1, 70, '%'
    );

    // Integer inputs for battery capacity and mass.

    for (const id of ['mass', 'capacity']) {

        const field = get(id);

        field.oninput = () => {

            if (
                field.validity.valid &&
                field.value &&
                (id==='capacity'?Number.isFinite(+field.value):Number.isSafeInteger(+field.value))
            ) {
                target[id] = +field.value;
                dirty = true;
            }
        };

        field.onchange = field.onblur = () => {

            field.value = String(
                Math.max(
                    1,
                    id==='capacity'?Math.round(10*(+field.value||target[id]))/10:Math.round(+field.value || target[id])
                )
            );

            field.oninput();
            field.value = target[id];
        };

        controls.push(() => {
            field.value = field.defaultValue;
            field.oninput();
        });

        field.oninput();
    }

    // ======================================
    // AIR CONDITIONING
    // ======================================

    slider('circuit','volts','Open-circuit voltage',100,1000,0.1,400,' V',1);
    slider('circuit','milli','Internal resistance',0,200,1,50,' mΩ');
    const voltsInput = get('circuit').querySelector('input');
    for (const voltage of [400,800]) {
        get('pack'+voltage).onclick=()=>{
            voltsInput.value=voltage;
            voltsInput.oninput();
        };
    }
    function setLosses(){
        target.include=Number(get('losses').checked);
        dirty=true;
    }
    get('losses').onchange=setLosses;
    setLosses();
    let mode='current';
    const units={current:'A',heat:'W',eff:'%',km:'km'};
    function choose(key){
        mode=key;
        for(const id of Object.keys(units)){
            get(id+'Chart').setAttribute('aria-pressed',String(id===key));
        }
        dirty=true;
    }
    for(const key of Object.keys(units)) get(key+'Chart').onclick=()=>choose(key);
    choose(mode);
    controls.push(()=>{get('losses').checked=true;setLosses();choose('current')});

    function climate() {

        get('intensity').hidden = !get('ac').checked;

        const acPower = [750, 1500, 2500];

        const selected = get('acLevel').selectedIndex;

        target.aux = 500 + (
            get('ac').checked
            ? acPower[selected]
            : 0
        );

        dirty = true;
    }

    get('ac').onchange = climate;
    get('acLevel').onchange = climate;

    climate();

    // ======================================
    // RESET AND PAUSE
    // ======================================

    get('reset').onclick = () => {

        controls.forEach(reset => reset());

        get('ac').checked = false;
        get('acLevel').selectedIndex = 1;

        climate();
    };

    function motion() {
        get("ev").classList.toggle("still",paused);

        get('motion').textContent = paused
            ? 'Resume animation'
            : 'Pause animation';

        dirty = true;
    }

    get('motion').onclick = () => {
        paused = !paused;
        motion();
    };

    motion();

    Object.assign(state, target);

    // ======================================
    // PHYSICS CALCULATIONS
    // ======================================

    // Mirror physics.py in the browser for continuous slider updates.
    // All calculations use watts, amperes, volts and ohms.
    function circuit(load, volts, resistance, speed, energy) {
        const delta=volts**2-4*resistance*load;
        if(delta<0) return {invalid:true,km:null,power:null,cons:null};
        const current=2*load/(volts+Math.sqrt(delta));
        const drop=current*resistance;
        const terminal=volts-drop;
        const heat=current**2*resistance;
        const power=(load+heat)/1000;
        const eff=load>0 ? 100*load/(load+heat)
                  : load<0 ? 100*(load+heat)/load : null;
        return {current,drop,terminal,heat,power,eff,
                cons:100*power/speed,km:power>0 ? energy*speed/power : null};
    }

    function simulate(s) {

        const energy =
            s.capacity * sample(model.charge, s.pct);

        const density = sample(
            model.air,
            s.temp + 20
        );

        const k = density * s.cd * s.area;

        const index = 30 + 2 * s.angle;

        const rolling =
            s.mass * s.rr * sample(model.roll, index);

        const slope =
            s.mass * sample(model.slope, index);

        const road = rolling + slope;

        function point(v) {

            // Headwind is negative.
            // Tailwind is positive.

            const windSpeed = s.direction * s.wind;

            const airSpeed = v - windSpeed;

            // The Python drag table begins at -100 km/h.

            const drag =
                k * sample(model.drag, airSpeed + 100);

            const totalForce = road + drag;

            // Mechanical power uses ground speed.

            const wheels =
                totalForce * sample(model.velocity, v);

            let batteryPower;

            if (wheels >= 0) {

                batteryPower = wheels / (s.eff / 100);

            } else {

                batteryPower = wheels * (s.regen / 100);
            }

            const load=batteryPower+s.aux;
            const resistance=s.milli*s.include/1000;
            const selected=circuit(load,s.volts,resistance,v,energy);
            return {v,load,drag,rolling,slope,wheels,...selected,
                    low:circuit(load,400,resistance,v,energy),
                    high:circuit(load,800,resistance,v,energy)};
        }

        // Calculate range at every speed.

        const line = Array.from(
            {length: 250},
            (_, i) => point(i + 1)
        );

        const finite = line.filter(
            p => p.km !== null
        );

        const high = finite.reduce(
            (a, p) => p.km > a.km ? p : a,
            {km: -1}
        );

        const best =
            energy > 0 && finite.length > 0 && !line.some(p=>!p.invalid && p.km===null)
            ? high
            : null;

        return {
            energy,
            line,
            now: point(s.speed),
            best,
            high
        };
    }

    // ======================================
    // DISPLAY RESULTS
    // ======================================

    const fmt = v => v.toLocaleString(
        'en-US',
        {
            minimumFractionDigits: 1,
            maximumFractionDigits: 1
        }
    );

    const speedText = v =>
        Math.round(v) + ' <em>km/h</em>';

    const distance = p => p.invalid ? "Over power limit" :
        p.km === null
        ? 'No net discharge'
        : fmt(p.km) + ' km';

    function showCircuit(s,{now,line,energy}){
        const r=s.milli*s.include/1000;
        const unit=(x,u,d=2)=>Number.isFinite(x)?x.toFixed(d)+' <em>'+u+'</em>':'—';
        for(const v of [400,800]) get('pack'+v).setAttribute('aria-pressed',String(Math.round(target.volts)===v));
        write('amps',unit(now.current,'A'));
        write('terminal',unit(now.terminal,'V'));
        write('drop',unit(now.drop,'V'));
        write('heat',unit(now.heat,'W',1));
        write('efficiency',unit(now.eff,'%'));
        write('load',unit(now.load/1000,'kW'));
        write('ideal',now.load>0?unit(energy*s.speed*1000/now.load,'km',1):'—');
        write('limit',r?unit(s.volts**2/(4000*r),'kW',1):'Unlimited');
        write('balance',now.invalid?'Requested power exceeds the circuit limit':
            now.load<0?'Regeneration · '+fmt(-now.load)+' W received, '+fmt(now.heat)+' W lost as heat':
            fmt(now.load)+' W delivered + '+fmt(now.heat)+' W heat = '+fmt(now.power*1000)+' W drawn');
        const a=['low','high'];
        const colors=['#79cfff','#68efbb'];
        const values=line.flatMap(p=>a.map(k=>p[k][mode])).filter(Number.isFinite);
        const min=Math.min(0,...values),max=Math.max(1,...values);
        const x=v=>64+614*(v-1)/249;
        const y=n=>184-162*(n-min)/(max-min);
        let svg='<svg viewBox="0 0 700 232" role="img" aria-label="Battery comparison by speed">';
        for(let i=0;i<=4;i++){
            const n=min+(max-min)*i/4;
            svg+='<path stroke="#30455c" d="M64 '+y(n)+'H678"/><text x="58" y="'+(y(n)+4)+'" text-anchor="end" fill="#b3cce0">'+Number(n.toPrecision(3))+'</text>';
        }
        for(const v of [1,50,100,150,200,250])svg+='<text x="'+x(v)+'" y="202" text-anchor="middle" fill="#b3cce0">'+v+'</text>';
        svg+='<text x="64" y="14" fill="#b3cce0">'+units[mode]+'</text><text x="370" y="226" text-anchor="middle" fill="#b3cce0">Speed (km/h)</text>';
        svg+='<path stroke="#70869e" stroke-dasharray="4 4" d="M'+x(now.v)+' 22V184"/>';
        a.forEach((key,i)=>{
            let path='',pen='M';
            for(const p of line){
                const n=p[key][mode];
                if(!Number.isFinite(n)){pen='M';continue}
                path+=pen+x(p.v)+' '+y(n);
                pen='L';
            }
            const n=now[key][mode];
            svg+='<path fill="none" stroke="'+colors[i]+'" stroke-width="2.5" d="'+path+'"/>';
            if(Number.isFinite(n))svg+='<circle cx="'+x(now.v)+'" cy="'+y(n)+'" r="5" fill="'+colors[i]+'"/>';
            write(key,(i?800:400)+' V · '+(now[key].invalid?'Over limit':unit(n,units[mode])));
        });
        get('traces').innerHTML=svg+'</svg>';
    }

    function display(s, result) {

        const {energy, now, best} = result;

        write(
            'energy',
            energy.toFixed(2) + ' <em>kWh</em>'
        );

        write(
            'power',
            now.invalid ? 'Limit exceeded' : now.power.toFixed(2) + ' <em>kW</em>'
        );

        write('cons', now.invalid ? '—' : now.cons.toFixed(2));

        write(
            'range',
            now.km === null
            ? '—'
            : fmt(now.km) + ' <em>km</em>'
        );

        write('now', speedText(s.speed));
        write('nowRange', distance(now));

        write(
            'peak',
            best ? speedText(best.v) : '—'
        );

        write(
            'peakRange',
            best ? distance(best) : 'Unavailable'
        );

        write(
            'red',
            Math.round(s.speed) + ' km/h'
        );

        write(
            'green',
            best ? best.v + ' km/h' : '—'
        );

        // Compare selected speed with optimal speed.

        let comparison;

        if (!energy) {

            comparison = 'Battery empty';

         } else if (now.invalid) {
            comparison='Power limit exceeded. Reduce speed or load.';
        } else if (!best) {

            comparison = 'No finite peak under these conditions';

        } else if (best.v === Math.round(s.speed)) {

            comparison = 'At peak range';

        } else {

            const difference = Math.max(
                0,
                best.km - now.km
            );

            comparison =
                fmt(difference) +
                ' km more at ' +
                best.v +
                ' km/h';
        }

        write('compare', comparison);

        // Relative air velocity.

        const relativeAir =
            s.speed - s.direction * s.wind;

        write(
            'relativeAir',
            'Relative air velocity: ' +
            Math.round(relativeAir) +
            ' km/h'
        );

        // Temperature and road inclination.

        showConditions(s);

        $('.hero').style.setProperty(
            '--sky',
            color(s.temp, 0.4)
        );

        $('.track').style.transform =
            'rotate(' + (-s.angle) + 'deg)';
    }

    // ======================================
    // GRAPH CONFIGURATION
    // ======================================

    let W;
    let H;
    let scale = 0;

    function resize() {

        const dpr = window.devicePixelRatio || 1;

        W = canvas.clientWidth;
        H = canvas.clientHeight;

        canvas.width = Math.round(W * dpr);
        canvas.height = Math.round(H * dpr);

        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        dirty = true;
    }

    const observer = new ResizeObserver(resize);

    observer.observe(canvas);

    resize();

    canvas.onpointermove = e => {

        pointer =
            e.clientX -
            canvas.getBoundingClientRect().left;

        dirty = true;
    };

    canvas.onpointerleave = () => {

        pointer = null;
        dirty = true;
    };

    // ======================================
    // DRAW THE RANGE GRAPH
    // ======================================

    function graph(result, peak, selected) {

        const {line, now, best, energy} = result;

        const left = 52;
        const right = W - 19;
        const top = 34;
        const bottom = H - 34;

        const X = v =>
            left + (right - left) * (v - 1) / 249;

        const Y = km =>
            bottom - (bottom - top) * km / scale;

        ctx.clearRect(0, 0, W, H);

        function text(
            str, x, y, c,
            align = 'center',
            bold = false
        ) {

            ctx.fillStyle = c;
            ctx.textAlign = align;

            ctx.font =
                (bold ? '600 ' : '') +
                '12px system-ui';

            ctx.fillText(str, x, y);
        }

        if (!energy || !line.some(p => p.km !== null)) {

            text(
                !energy
                ? 'Increase battery charge to compare ranges'
                : 'No finite range at these speeds',
                W / 2,
                H / 2,
                '#bdd6ec'
            );

            return;
        }

        // Horizontal grid lines.

        text('km', left, 14, '#9cb6ce', 'left');

        for (let i = 0; i <= 4; i++) {

            const n = scale * i / 4;
            const y = Y(n);

            ctx.fillStyle = '#27394c';

            ctx.fillRect(
                left,
                y,
                right - left,
                1
            );

            text(
                n > 9999
                ? n.toExponential(0)
                : Number(n.toPrecision(3)).toString(),
                left - 8,
                y + 4,
                '#a5bad1',
                'right'
            );
        }

        // Speed labels.

        const speedLabels = W < 460
            ? [1, 100, 200, 250]
            : [1, 50, 100, 150, 200, 250];

        for (const v of speedLabels) {

            text(
                v,
                X(v),
                bottom + 16,
                '#a5bad1'
            );
        }

        text(
            'Speed (km/h)',
            (left + right) / 2,
            H - 1,
            '#bbcede'
        );

        // Gradient beneath the curve.

        const gradient = ctx.createLinearGradient(
            0, top, 0, bottom
        );

        gradient.addColorStop(0, '#59bdff40');
        gradient.addColorStop(1, '#59bdff02');

        ctx.save();
        ctx.beginPath();

        ctx.rect(
            left,
            top - 1,
            right - left,
            bottom - top + 2
        );

        ctx.clip();

        let first = null;
        let prev = null;

        function finish() {

            if (!prev) return;

            ctx.strokeStyle = '#73c8ff';
            ctx.lineWidth = 2.6;
            ctx.lineJoin = 'round';

            ctx.stroke();

            ctx.lineTo(X(prev.v), bottom);
            ctx.lineTo(X(first.v), bottom);

            ctx.closePath();

            ctx.fillStyle = gradient;
            ctx.fill();

            first = null;
            prev = null;
        }

        for (const p of line) {

            if (p.km === null) {

                finish();
                continue;
            }

            if (!first) {

                first = p;

                ctx.beginPath();

                ctx.moveTo(
                    X(p.v),
                    Y(p.km)
                );

            } else {

                ctx.lineTo(
                    X(p.v),
                    Y(p.km)
                );
            }

            prev = p;
        }

        finish();

        ctx.restore();

        // ==================================
        // RED AND GREEN GRAPH MARKERS
        // ==================================

        const red = '#ff606b';
        const green = '#48e8aa';

        function mark(p, diamond, below, hideLabel) {

            if (!p || p.km === null) return;

            const x = X(p.v);
            const y = Y(p.km);

            const c = diamond ? green : red;

            ctx.save();

            ctx.translate(x, y);

            ctx.beginPath();

            if (diamond) {

                ctx.rotate(Math.PI / 4);

                ctx.rect(-7, -7, 14, 14);

            } else {

                ctx.arc(
                    0,
                    0,
                    hideLabel ? 4 : 6,
                    0,
                    2 * Math.PI
                );
            }

            ctx.fillStyle = c;
            ctx.fill();

            ctx.lineWidth = 1.6;

            ctx.strokeStyle = '#111f31';

            ctx.stroke();

            ctx.restore();

            if (!hideLabel) {

                text(
                    Math.round(p.v) + ' km/h',
                    clamp(x, left + 24, right - 29),
                    y + (below ? 23 : -14),
                    c,
                    'center',
                    true
                );
            }
        }

        mark(peak, true, false, false);

        mark(
            selected,
            false,
            peak &&
            Math.abs(X(peak.v) - X(selected.v)) < 85 &&
            Math.abs(Y(peak.km) - Y(selected.km)) < 40,

            peak &&
            Math.round(peak.v) === Math.round(selected.v)
        );

        // ==================================
        // GRAPH HOVER INFORMATION
        // ==================================

        if (
            pointer !== null &&
            pointer >= left &&
            pointer <= right &&
            right > left
        ) {

            let p = line[
                Math.round(
                    (pointer - left) * 249 /
                    (right - left)
                )
            ];

            if (
                best &&
                Math.abs(pointer - X(best.v)) < 7
            ) {
                p = best;
            }

            if (Math.abs(pointer - X(now.v)) < 7) {
                p = now;
            }

            const x = X(p.v);

            const tx = clamp(
                x + 12,
                left,
                right - 142
            );

            ctx.fillStyle = '#c5deff66';

            ctx.fillRect(
                x,
                top,
                1,
                bottom - top
            );

            ctx.fillStyle = '#071321';

            ctx.fillRect(tx, top + 6, 142, 53);

            text(
                Math.round(p.v) + ' km/h',
                tx + 9,
                top + 26,
                'white',
                'left',
                true
            );

            text(
                distance(p),
                tx + 9,
                top + 46,
                '#8dd7ff',
                'left'
            );
        }
    }

    // ======================================
    // WIND ANIMATION
    // ======================================

    const gusts = get('gusts');

    let windPhase = 0;

    const streaks = Array.from(
        {length: 12},
        (_, i) => {

            const el = document.createElement('span');

            el.style.top = (6 + i * 5) + '%';

            el.style.width =
                (22 + (i * 17) % 49) + 'px';

            gusts.append(el);

            return el;
        }
    );

    // Keep the whole conditions panel independent of the gust animation.
    function showConditions(s) {
        const wind = s.direction * s.wind;
        const magnitude = Math.abs(wind);
        write(
            'grade',
            (s.angle > 0 ? '+' : '') +
            Number(s.angle.toFixed(1)) +
            '° slope'
        );

        write(
            'weather',
            Math.round(s.temp) + ' °C'
        );

        get('weather').style.color = color(s.temp, 1);

        write(
            'windNote',
            magnitude < 0.5
            ? 'No wind'
            : (
                wind < 0
                ? '← Headwind '
                : 'Tailwind → '
            ) + Math.round(magnitude) + ' km/h'
        );

    }

    function animateWind(dt) {

        const wind = state.direction * state.wind;

        const magnitude = Math.abs(wind);

        gusts.style.opacity = Math.min(
            0.95,
            magnitude / 70
        );

        if (magnitude < 0.01) return;

        windPhase += wind * dt / 160;

        const width = gusts.clientWidth + 160;

        streaks.forEach((el, i) => {

            const x = (
                (
                    windPhase *
                    (1 + i % 3 * 0.25) /
                    width +
                    i * 0.382
                ) % 1 + 1
            ) % 1 * width - 80;

            el.style.transform =
                'translateX(' + x + 'px) ' +
                'scaleX(' + Math.sign(wind) + ')';
        });
    }

    // ======================================
    // SMOOTH ANIMATION LOOP
    // ======================================

    const track = $('.road');
    const trees = $('.pines');
    const posts = $('.markers');
    const roadPlane = $('.track');
    const vehicle = $('.track svg');
    // Dimensions in mm. Rear offsets for the i4 and Taycan and all tyre radii are illustrative.
    // Brand artwork from https://github.com/filippofilip95/car-logos-dataset (optimized PNGs).
    const logos={
        "byd": "data:image/png;base64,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",
        "bmw": "data:image/png;base64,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",
        "mercedes-benz": "data:image/png;base64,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",
        "porsche": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEQAAABUCAYAAAA7xZEpAAAwPUlEQVR4nO18B5hdVdX2u0+7vc3c6X0mM5Pee0gBUkhAmhSpCoiIigp+ooKKCOLHJzZQokjvSC8BAoQQ0ntC+qTPZCaZPreffv5n7TMJwaAi4P/5P8+/eC5zc+vZa6/6rndfhs9ZWhffEA+XDyyyHdQoireICWIZRF+1ICmVgiAFLQtxR2BeB2LAZt4QAJEJAiRRgmmLjgMbgpNLCY6VgGOaIqwEbLPHNI0WZmsH4ejNatZoEyStJd3e3lE8+dZOxuB8XtfPPu0bna23KL2qr1jwBxqZGBwkiGwoE6Rq28EAyxbyTMuKwNKhWwymrgOmCk3TYBo6EqkUTBPwe2QIjgHHysGxHQiSDNMRIHoiMJkESRTgE20EQyFAFMFEGYoErjIwIaUIdp8gSi2imWkyTX0bs82tqb72feXTBxxg7Brj36qQdev+LNfLfbUOlNGCoky2bWmyycQ6XTMjcExkM1loahammkUylUY22YekytDT04PetIlEIoveZBaSLOGrF0xEPCLj909uwvL1BxwJBhw4kCWBSSJDeWkBbv7GLKS7D+KFxS1I5yxEQx7kx0LICwqwDQ3xgjyEgj54vV4oviC8Pj8Uka7UTMuyvEtXUzss21pp57qXypnYnsoLfpv7JOuU/tGTncvuDMFrj5NFaa7g0aepqjTYMK1grrsTai6HbDYHTVXRlzFxuKMXew+raKjMw9nTy/G9u9ZiwZJdUAQbZNEerwc+j4itezoxakg15kwuw0tvbcTg6jw2oKIIpmnAdCTYlg1FsmCkDuP9zQnc+cBKDKnLR28yB82wwZgIxzHxxZkDccaMeryxeDPOmzscPUmGbLIXthgMekR7TCCSN8ariJdKciSHfOza98ZXF1smey/k860unnl3+ydWyKaFlwbK8odMsG37LIeZc2zTbtQ0A8nDHUgkUpA9fjiWijeX78OuAz1oae12MlmVCYDTlcgy3WLOrAlXsPbOhDNuUJx9/dxBCEby4A/6ITgWzvzW09AtB5ZpwrIchMIB1FTmw3IEmJYD2zZRVpyPvIJiHOrYjwFVMTzws1ORyjL0JtLoTOho68ghP+bDlp1H8MxbTbjii6MRgQ0WrwAcGwsXb0ZegYaS/ACy6aQvFAqMDPiEkR4Z16dzubb9C76y2Ibz4r5D2XdmXfNs4gSFOI7DWpb8ZKikKOcKMC/IZTKDbMtimYyGnqSGts4kNu7qRNuRHnzv6plYtr7d+dNTK9mX5gzBuIZaVl2Wh7LiCHtzaRP++Oxm2A4gMICJHocFCtkH+3rR1dGE/R0ONN1E3GfAciTMnlSLHXuPYN/BDlg24wpKZg3uWkufuhaBgJc+BLGCEhRJAGM2HMuBYYlQPDIefW4VJNkLyRuC7OTgMBveYD7++m4zBg3Q8Z2LhuHb81ehqrIUw2r8qCiJI+S1SiMB4RJFci4pi9q7tz8z7xWwyPODzm9YzditNldI36aHI6IsP2+bav2R9j7ojoyWjhy27OnEqvW7nI7OBPP7JKzYeBDjR1QgayoYPbgE3796OgzLhCgweGSGWCwC5tiQ/XlQZBkLlzeh6UAnfJKDWMiHZM7ku+AN0/MSLjtjCLoS9Tx+OKBMI2Pf4TRu+d1rMCwJlmlB4hlI4JYjinS5GiSmQ/IEwSQFe5q7cdY3n0Z5noCRwwdgRF0UybQBCRoMW8Cq7b3Y1ZzGa0sYwgEJY4ZVYVxjFLWlAXgFrT4vYHyPidpV+xewkQAOcoUInrToZOEhl+hSPfjdw++hpbUT5QVBzJpYzyaMqEAsFsCcK/7MM4VsZyHKHgiSBOhZGLqJULAQtmXBsBzAsaCpGqaPrcZNV4zh8SMU9qMvK+CqHz2D+Y+8g3tvPQe3zF/hHGpPMEEUeHy3LAvpjOaEA15m6wl4FBm7DnTiih89h8rSOEoKI6gsCaIwL4TGGg9SmRxK4j7MHhXCvg6GBe98gCdfsdB8JInZk8rhmAZgmzjv1AZn3JghbNOONixbvx+LV+9DeaEfd1w3DYZoQrKOSJZlyMdcJmwzLWlb2ZKSAqzYsg2vL9roPP6ri9jEEaVQVR1b9nTjvhc2I5XREPIpSGoScqoBHQoO9TjYf1jF7j0r8MLbWzGwpoBlU308C8SCIhs8pAaZVAqiNwi/V8W3Lx6LvoyFRFrHBXOGMsPQ4fNIsB0HDpNgaCoLhILw+XwYWRfApXPq0dqRxo7dh7Bm0z4k0xpX+rcuGo2cmkMk7Mc3v3wybDGA7p4kent68Z1fvc9dlmIVBeF7/rodlctaMWlkBS6aNwJBr42te7ohyyKKYia6u2U7nRXMD4NqUrMYBB22Da9HgSxJ7GCHhnf/sgLrNu8HE0Q0Vkbwi29Nw5RR5Vi6sQVrPmjGBdc9ilw6BZ9HRkFUxrSRJZg6thaSYOOiOQNYXiwEMVCMaGwATEeG5A3iytHnwGEyDMPAwKkOTNOC1yMil03zeCFRdDZzUDNJVA+djElTDoJ5olBTvehoPYBkRkdXTwYRn4nDPSrCPg80S4LMTORHZBTECiGJ4G5GyqBof+35I1gy62D5xoN4fuE25Ed9mDYyjqCnFoI3Ak3ttFs79eyHCikn77EFy9QhCw5My8Tzr63A6EGl+MaXxqOxvgLlcQG+QIjv5NjGOPvJVROhiDYKCyKoKC9CXkEBIrF8KIEITFvGiDIBmqqjtTcFx+yBajIY2SbYuV7YDoMFBttmkEQRwydMwW2/ewELXn8fHq8CSZJ4DIpHvYjnhxGL+JEXz0N5gQ9lhVGU15YgFmQYwGx84bQwkoluyIoMPd2JXM7GOVMrMbAqAs1kcGwLyza3Yub4WvzgqqnIqRo2bG3B5qYOZFQDIZXik63lhb32hwrZmzQgs5woK4DogeMA/3XtmTh5TBGYIEHN9AKij++mpHhQOWAgLhkwEI7o4dkinVGRSyXQe6AVqrYPTrYboiRBFm2EoxFIzEQAEmQvoARJEfwiIEgiT8V+2URLawd27jn0TwsnxsAtkpRUXhRCVWkUjbVFaKiOo7YihqKYD1defBKoFE70tuPHX5uGFVva8deF25DKbUJ5YRAnja3G1y8Yg1A0TgUvbUAqVliufaiQGbdawoqf6WRmsDVEIiFQxnMsHaqqIRgrgw0RhmlBtWQcaetGKqvyhQc9NnzBMPySg2BIhhhyEAjVAKIXAnOQTvZCEPywbQsOEyFKDKaqwREEOBBh6hn+nCjyMvOfCm1WVjWQVRNobU9g9QekxK38uVDAg5KCIIYOKMCIhjhGD8zHnCllOHN6JZLaeKxdvwfLtybw2uLdeHXRdjz9q3z4PUlYRi7jjfiNjxRmVDarqoZ4xINffncWKvIYfHnlMDMG2jp6kOhLUx6AxGyEfDYieSH4i/MpRaGvtweyNwDbciAHS/HMwk14/f1dGDV8AL40pxEhoRdMCkBwTFjwQ5QsWJYJ2AYgeSHwdPrZhYI+3ZoOdOOFdwBFFlFTFsXoxihOHVuEobUhnDypBp2dVfhgTxLM0SH7Y3BwxDZyPbxBdK+Eiqi1AiQlgKHDBmNAXQqptIrt2/ZBS3fDp1goKchHOBqFZWiwbBGCIGLDrk7c+8RKDBlci7OmVqOhrhg3/W4xHn3uPVxz8SkYVh2Gke5EpK4WGUNGX18SIUHjGUCi/wkKTDUNmym8wvy8RTcs7DrQzW9PLdyLovwAJg6OYtbEUoytDyLAEtAzOo7vlY9tDS0wk7NwYN9Ovpshn4PCqAhvcTmo4epMaHjkiY2orSrCtBH5ONiZxSXXP4YJYxoxviGI6kJg9Y4EHnhiIa697BRcdc5QxMM2wkX1uO+ZNXjh9dUoLyvEaTPHY+ZQDwwtAVkGJI8P0BKuL/ybpb07g5eX0q0VFUUBzBgVx3nTilBe4DlRIRAl3oYXF8V4EKRWnKpHxzbQZwRw+fcfQXVlCaaOLEY0L4pb/rwQpmXhm5efjDE1DPmFpXjlwYUIBf249sovoCqchC9ejV/8aQmeef5d/PSGCxBwOmA7nejtiyAvRHUQ42brOBYMwgP+L0pLewaPvZlBJmvj9msaAez+qEJsCPD5PNBzSVC2MU0TtiMiGPTgv+9djM5eFb/+8Qw0lMmwIaG5rQ+jhtZiWEMpWrp68M7mPXhr8UYw5jj3P/kudMOE5azF/Y+8xi65cA5KyoowvKIAal87dMPgmYaCLHMkmI6IKy+ajoljqiEIjNQE29J5jHGOIhSWCtum5o8iqwXbsXlnzO3KJrO3+c2m2EStAAVx2+q3PAe2ZcDhb3aFMialrEEVQRgGrQh/oxDTdKgnIRM2TAcCs8FsHSYieG/1bsw7eSiG1nggiF705Rh0TcO2nQdwxpV3o6OrD6IooKI0TjULO9ze54T8IvPIIi6/cKazv6WVXXndXZg0thE/vWYivMwAk3ywDZUaSzhMQL1XQoECmHyJNmSZLJbBYm5JL8oyBNhwTJ2riNoFmzkQDAZbcCDIDHaKQRDJsh2exaDJgGXxVO1AgQVXkSIT4IgOBIfBJ8uwhA/dlSuEvqBb8XUxMwPboC9kCISDUHMGTJtBMxyEAx68uyWHv768CBs27eaLGDuyAbUV+RhYX4bCqAcRP+OgjcIMJvlCUAQLajbDcmw0Eok03lq1H2+t6cDFs2uQyyRg03+2A8fScGDJejQ9vgyyV4FmWfziFFHk6qHrOz7C8AXBgem49iMKwrHXeEUJluPAoKpblKDZboNokMU4bgVrWTaYwOAYDipOjaGkzncMKDtqIY4NlqXIT9pMGQE8+exmnDK5AXWVEiJBD35z/0IEnlyKEUOqceE5U9FQHkCBT0M0FkEsRnWLCI8iwHEEMIL7QBfggRmWuBvoeQpKC4agL8uQyppw1AzBAzyGCBK5D4PokaH4PLAMg2uBqliuCLKifo3wvphRWc4g0FWTcvhfxq1N5+9wwEQBKiyuVN2mmOgqjZQFiSArB6ASXxEhe4Jqve96C3jzuCwjirZty5BlD9ZuPoKbf/UiJoyoRiQSQHtXEheeNRUThpegptiD4pgHebEAfB4PX7wgeXi/o+eyvGGyHMrj7i7ajEBQA75gAOWKjrCchZFR4fH4eRsg+SIwDJPHLFKcRe4i0iJd96cNOur5dJ9B4K8zHTd+sH5NkTLI5SlMkMWQhdALDFgQIcDqfz0pk95PW6abLnQhe7xZzJjBzfI4hXjgGFnKg9h74DB/bPXmAxg6sBL/c9OFiHlUVBX7EQ75eHMmgoKcxRcjmCo8/ij6shZEbxgROQUjl4BMoLqhQwqGYGR7ICoBhCMhWIYKU8/yOGLpOTcuMMaBJdFxd1FitGgHjB6jraXutd8NyM3IbUyqn+l9rukAjrvzumVBYAyyKMKkwCrQQgXwFZOi+xEsUpxIsco204zRNx0fVG0Tfp8P2/Ylccc9ryEa9kPVDHR0pzBicAXich90nbID7aoPi9Z2I6FKmDuhGKI/hDsfXo6mvS2YPWUwZk+qRkFBNVq7TchIgalpMCZz3yWvdyyD4ymEttL4QYDhomy0w44DRSArcyBQsONm4CrLK0mu6zBwC5EYD7PcFQRBgMWtgpTlhgT+b/o+/jHkdvRaRnrjMYWuh3qq46vCDy2EyWRzUBNHcN1XTkV9bTHSyRQOHu6Dnk2i1+/nrXdlSQj3Prka9z+9FLdeNxteTwVu/t1CrF23Dd+/chImDvFBEyPOJTc8ypoPdeCMWaNx6enDEPW6PQtVp5TWaQEOvDC0XkAOcZM2DZMvRqMWQRC4edOiDFo8vZ67EHWwVCFxf3GzFM9U/f7lhhD+x3TIUoR+BbkxhiIJWQ9XFs+8Mnf3ExTiwFENXUdFgYiLZtchEgvC1PJgO5XoTBn4+R0L8NWzByG/YCLuf2Y5rvzieJw9oxKtGRHPv/we7vv1tzB3XAxSpBwXXDufJTI67vzpV1AZySES8kByNCiBAtiWBtgSL6t9ggFBCYBCZyw/jGx1HJIicZMnH6dAS9mTUC+yCJkURIHTMPstB/Bx63Ggmgb8ksLvG7YJmUARC5AIvLYd6ILNX8s/r996mOnAG/ZCkHwfrxA4Njy+ICqjEkzdguj3Q/H68IMfvIiCiITTpjZg+5EM1SDOnFPGseY+hidfXYpcTsWiFTuxbLWN3XtbeKP3wtO/xrrV69GcknAwacC2FDAxA9vU3R0yVP6t1NjZ27fDLIjCPn8CNNuA5W4eX5zgEIhEpYAJ3XE4EF1W4EFRBEilqdiibEYWb8E0bA48iaIDZmuAacHSGAxK7YoDSXA4LGlDpiQCUVQQKQjwuu5El3GYQ+bIOB5Kb1R4a54Rwtje1Opcd8UpTPSEsWnrDqRSWXbFf92H1jYCeyyUlxVh9dptyM8L86Ju4ogarFi+Dlu37cSoEQ2wLdfXYWjcbCnQ0RpocY6u8XDnmBokWYTtCLBU1a0TTMo5lDZoRyWIgoG2I73Ytd9CaaEPt/15GQ+Mxzb1uH6ITzeZw8Eovr6jBRe5F0USblkMt3xtLM45pfZEhdiOxQRPgEddjzeMA4d6URIlTcrQDJO98vZmvPjmRmzath9FhTFUlRVg7vRhGFDlgr+KIiMoZGEKXpRWD8CO5hxOmz0VNZWFeOX1pRg+uBorVm9BQ105hg0sx/7mDqzZsBM1ZTHsa+7GsIZi9HT1oqQogqEDqvHaoq2YNq4GLyzcjOoygvlMdHQmMXN8Jd5Y1oJExkZ3H1nZZxNuhUej8EeDKuuzjRwch2H7/gTOvXo+vv2VGXCE3ejq6kNvbwqjh1fjuq/MxtABcZTnyxybJIBYFG1uUZIcRjabRn6hiB0HaRBlY1fTfrS3d8E/poFjKZ3dSezZ24JNOw4h7JNQVeRDV6eAjo5eqLksWg+bMHUVG7YcQCQoozelI7O7AwOrYggHZB6MCcQS2Id+/1lEFETCXlMnKMSBrfOBjywhGvXD65Wd2+55g4kiw7SJgzF72mCMashDWdyPaEiGxyPBojokl0SkqA7vrmtHX08bZoyr7m+iyN8tlFeWIPLBLqxauYEPnqIRP7btauGQgtengD7fq4gIBT3o7Enh4KFW7Dsg8gKPxgadPWnUlASRH/FC1zJHC4n+uPE5KITSvyMePtFCCPCzdGiWiG/9+BG0dya4GRUVxHDTdWegNk+H4lEgMhMJw4dXlnVgdH0YgxuG4lcPrcTbi9c5P7z2NJZNdKK0vJSgfN6x+iSGwngEk8Y2IJ1OI54XwUo9hZqaco6wh7wOxo30IhyUeX0ysrEQQZ+ESEBGS1s3YlE/byR9ioP8UBTJLMUhmxd0n4d4FInS8rHgc1z77+Z41ZQwuLEKQwZW82i/buMulOeLaO1S4ffCycsLs2t+/CymTRqEkrFhrNmZxKNPv4X5d1zB6iJdyC+uRlsmDNNshmUaKI4H8MUzT4Khq8jni9Nx6vQxcEyVZw6RWVj3wQGU5YmYO62RA9ZU/dK8pqGugKpInh5t24DgeNCbSvOu1zY/HwuxqOLDxyNmjAom6nivPnc4ggE/ehNZnDezAe+ubcNjL652/vjTc9mmfSqOdPTxx+P5QfzsL4tx/lnTMa7Rj4C/ESt3ZvHESw9hzqnj+ytbm0/xSDk02eNZxtSRTqVw5EgPnn5lFR5+bgWuu2w6nnx1A6qKIzhz1hAazvTjGQaY5VaVxCWh8GdYwNC6CC46re6YC1EFTTo6WpVSaicLdLFrqj8+LL5o4yFI/K0NFWH+vhMUIkmSSm/0iAbK4zRJMxCSGYSqKnzn9t/h1El1rLaIYd2uPhQXRFFbEUHG9GL3vlbncHsXu+nubhxs7cXmLXsxbsxAjo/wNMgrSUqzNr9RM0Wpff6ji/H7+99EwCfjyi9OwK33vMEX9fwfLofXIyCXcxfK+usMAqjdxdPCHWdMdYQN8Q3gaZ85Jk+zOqVpzQaTGf9+gm1JI6Ig8a4YAt0X3b8SVcsM0aoo0oZ9okKYJKQp99uODINyvkiNFjGAbKTSOVSWFyIQK0BdrYKWtk7ccMfrWLpmF9o6EiwWCaKrO+VUlOazs06fivGj6nhApY/nPUR/z0AX0NHZgxt++hBee3cLV1AmZ6CxtgDjh1di1aaD+OWfFuG3N30B5cWE4lNFanLWUEefBr+H/kmwgYMjOxPY9cRueLzysVJdo8E7GBSJAr5N1Q23FCrXqXeh8t/sR83cStjG1J9MgackcmLa1TSdKZIXgVAImprhhRNTQogGgMnjBmLlxmY8/PI2PPrsUnT3prFtTydOnz0JQxtKnMKowoKKzfyKDaYEUZgfwIomwkrdQoiUw61DFtC0uxmH23tx3tzReP6N9dwqDrYmUFQQ4e5AHJFsRgVsD48xNEp4/p09OHQkiavPrOZNHncRU4VBijZMjnnQ97jNHimG5oL9zV1/N8whAXK7/vu8I6biDxIUjy93IsjMLxrcvxXFgz89t40XTvf9+uuoKctzfnPfa2z1hj2YffIo5xtfnsVKozaiAYaAT2F00bwZJ8qclUEsFObBEJDduEHWQRdm6pg8uhpvPvZdPPDMcjy7YB3/alXT0d2X5tt85smDUBDzcOvs7Mth2bpDePzNXbj+kpEci+WXauhwSGEEKjEGnXafA0XUIbtVKGEdEvUzVBGTtfQrgDePlglZEF0IUpKga+nsiS4jyq0E5vCO0+dHR5+K1xdvwewv/TfBf+yar3zBmTWpFrUlPhbwWPD7ZL5I09C4H1NGcntQ2gk3cBGwaxoUCBlS6SwOH27H2CGluO+p93HLb149thcPv7AGpYUhPPTLLyLoUxCPeWEaOY7APfzqVhzqyGDZxlZneG3NMdPmtAu+226H6wJER12Cpv4uWE3FPweUbBcuoLKdlEFKEkTGe7VIfmnfseRy9I4ssywtiMN9JqHQ7lhge1MLhg6pxbUXjmGja0QWD1nweSWYWpYPxckqeOdAO8OjmAvqHEW8yDo8iog/PvAaLvz6PbjrT2/gF/cs4FZxVDq605g1pQHnnjYM40cU8/qFOuBoUMT1l47k/LKtu9vZkU6VB2R+vQQP8Jjnfo+HuCocb3VBIuqKufacoxlH4NdK1kRXTP8n1RExR5DlE/EQUqkgyvB6FazcnnTufuANNnRQNUzLxqL3NyPxzXnIi+gwDRGiRwSTAxCYRZUEn8KRJRDIxJMeZ5y5O0jUp6dfWsZhxHvvuBynf/m3PG78rSxbfxBbd7Qh4HGQ00wYWhYhHzBzQinOnF6DPYdSONSeRWmc81pcxfMmze3ZNNPk9/nCbcqWLueEP0vgk9vuQaHsRwUZJN44KvzjXCV/VCGg1ARk02lEFI394keXYkR9FLoBp+VIggUkDbYUhqOpMFXqeWyYEDglkrinjGoEgViEGi+63AsGp0W9vnA1vnrRFJwyeRCuveQk58mX1zHa9eNl5cYDmPPVhzmgndUsjrHGoz5c96WhvJ3YtrcHOZ0AH4kvjeYqzCI9fxSAztgGPITvguKNCwQRruL2uDTmIHSQXAqQZAGKRGOO47VwVKhuYQyh/GIMDNuoqa2BR8hB8viZIwQgCzpfHA9MkohMKg2Pz885o2RvssQ4yYUxCb5wHhx7HyTZh6Y9zcjmVAxpKMMfH3obmm4zHuw+RlJZnd+OCiF01/96Of7rspHO/BsnspDPndHQgCqYLyJ/jBeOKHB3ITY0dfqKJHMgmlspoWUeiT9G7CrRS5ACuZUERsCQDSgR/1Gs8aMKcQzT0gTRWbfPZrrBHEqRlkloOg1/iFxEGnbJb8QGJO8QhQwjayBcgao9CsiWpaGi2B1TWrqG/GgefvTNechmVTzx8mqMH1WPYQ1FkKRSDBtQhKcWbEJb57Fm82Nl3OA8Nq6R5kRpHDyiwzYdROvjKBhRA8vUAIG6YAWC2csZQTAzkHx53GIdLQkm+8DkECfiOYIPzO6PRQREB3zI6UbyBIUEvay7PZ3Tr/zGHZ5Dh3s/NeWb5JSpw3HFJXORSvQhL1iOcEMJUqkcRg6qwI1XnwyZTeVzYUKwLpg3DB/sPARmm1i+qQUPvbTlI581e0I5Blf6kExR7+PwzeTjCzkAT7CSz18EW4dEcL2dh3RWg+QJgwn9KV8scAvEnAqNBlRIwxEVMCMDSfHBExEJGONkGZIP4SZDV70+vxUKhfFZJdGXIMIdujo6eawxeB4WsHnXYTTtbeMWRQ1cKqOiMN+HudNqcfaptZg5oeYjCFh+xIcfXTECkkiVLsUPB8mM4QI6VPNQxsh1o2nHNtz94BIsWr6LA1WUincf6MXeNrIIijlugUZQA1kLrBxEb4i7lWFLFkIlrSco5Igpd/kDwWx1ef5nVsjeg53weiS0tCc5mEw75ZEsnD1zEB56fg003vRRj0JNmwEtpyKZzmH8kHwMrs3HvMlVKCsI0JbzAs3QKUBSceegqTmNqkIF3kAEEnJY/8EBXPCjJViwohnMyCLVcRC3z1/inHbNU/ju7a9i89aDPAA7tuv2um6CCQrnuVCWEpiQVWwzeYJCNjatTcgeHK6tKfvMCulLZtG8fz8CfgW79rdzpJva/gvmjsDkkRWc1340RVMwInP3KyJ27O9Bb0rD5WfU4+W7TmZFMS/mv7iHg0lUlKezFrbuz2Dk4GI43ji621vxg3tWcw78ndefjGnjyvDmmk786YWdbMb4avz2B7MRDzHYWh8n5si+MG8cedEmBbjLAkIqle7tOUEhc+fdQ7nzUGPjh4DrZ5GnXl6N6RMH4qU3NziiY3BuOzGRz549vH/u6yqDiHkHWnpx+32rec/y2xsmYHSDH1SIxiJeTBtZwDOLLALvbe5DXbGCqpII77HW7MyhqSWN2rIQZyrs2J/Avc/tRFlRGD+5ajQaq0MoyA/i909txdnfX4wf/OY9ZDmbmlzQhOIPQpA9+8on3NR9YulOpZQtbBk+fNDcz0Mhby9vwmXn9SAakNhby5pw8sQ6ZLMacipVt1Tnu0F1b3MvbvnDMkwZWYqvnzcIIa+Njp4Mbv7jJpw6thgzR4eR0wy0dmtYtzOFa88sxbb9CexcuhoPv7SRf9em3b04/duv8dpCN91Rwx33r8LpM8fgjff3YMGS7Zg3rRFThsTRmyR6mI9jx15/hKgQHxx/3R9lu6npFQMbqlFSGMaRjuTHnqb52PRzwoNuIfSTu57HI7+6FM8s2MgZgqMGFyOdzvWTW1zwhwLu5V8YgtMmlyCXzaG9O4fbHtqJxqogzpicz5lFibSFBxe0Yu6EAvzyyf14e007qOuvrYhi7oQi5MWC/PMpIGuGia5eFbtbs/juHa/xSru6LIqbvzYFpVGT1yqO6ANy7ZB9NbAEz4a/u5Sedb+rDNaN3fjBtn156USGM3M4lkuOZeoc8+Rjjv72+6hQoWRT6d7P4qHTUyS6rqO6JAJ/UMLdjy/DtDE1OGl0OX+cEH5eJRFVATY0TeV47fptnVi0th03XloL29Q4bfzRhW3OjOFR9sH+NHYdTGH8kDhqyyKIBWX4w3mQaSrnFV3A2NRhMR/6evvQkQDeWL4HryzZi2mjSvHA7adzV6ETXoFoIULxKi3R0zmybMqtO//u3pqZ1W/1rd0x6/0758MreyGaDJZsQ7YY3y1DdktgRqNA0o4MMJ1G9q7eSClEZyDsgZSTyaqIlIVRcf4oPLOsCXo2hzNm1KGq2MchAp3gRSqvqeS33KG3BB09yRwWrevmI5EzJhciIAvoTEuoqiyGPxRANJaHCDU7NALT0/2FOx0uovmUCUtPI2VGkE70YvG6VtzzzGY8cvtcDK+PIJOzEY1FKTBv2PLSH6ecfOvBY7t7AkHUNowX/VXFs3pb2qEnVI4pGEcbtX5yLQ2becdILTU1U3+jWT5z7p/aU6nfc6gHieY+nPXFYTgUAJ57ZxfvZgdWR1BR4EUoQACPhXQqi8NdKvYcSuNwVwY1xTIunlUF0RdHrLgKQ4Imh/78fh9y6V60t3bw8YXH44VEjSafASs8PUMJISjqCBeHMG9qJUoLQoiHJdhSEIKURaiwDoea9795vDI+ViHp1gOvh6rqU8VThoda31jLMUmFihpClygxuFvAFyo4NHq0EVQUZKlWIOz2aKtNoC8VT1RVemWkejLY8OeVKBlRgMunVKJbEbGztRuLN/ZxZjKV/YokIM8PxKMejG30IxYKwBsrR0lxPhRF4vWLYGtYv/YD3PHQZoxpyMPFcwfCUvKxZHUTxgyrRn2li4JRyQ6F0H+Vn9UbM5hAQxt6og2SN4JcNqvu3HHguX8aDkHLTS97Zt/SDee/8fVfwO/xHWPfuK22y77hHC+yb1LCcW+m11Fwo3ab3kUKcpk6Li2BFk8uFS8OI1gShFzqReHoCLqJEGyJWLW1HV09OT6wvvbyU/kBg3UbtmPV1l6cNr4A8bJyfOG6FzGkJoaffetkjqVcftNrnPd+wyVjMGlsLYJB4qXbyGSy7riDrkf289MWlp5FcWUNUlm8Vzzh5pkf6f3/ziFEJ5fs+kP52KHnFjWUi91Nh8FkkbNxDOoNOBrlqsBlXbiABIHI9BrCKl2akwvA8HMwnKtBPQijiSB3ue72FNrbEhA2AL6yehQPr0Nfn45BNTZ8gyQwm46u2tiztwlX37ESZ59UjPLywXhp2UG0HE7iD9+fiqKIgzvvW8cb+7v/awrq6yuxccsB/OG5nciLBvHDKycg5PPzLt02smCy3+WmyCE0t+x+8G+VQXL85h6T7a++vlL0yusHXjATumnwXSY5imDTInkXTP8+7jka+hA8Rx/qImauy9Bj7qP9RBV6nmhOhMVK1FU7cMwsikqLMWJ4LQY2lKJx8GAOVj377iF0Jw2cNaMG+cXlWLV+Dz82UlZSgMNdGpZsbEdlcYivZO2WNlx562Jn175OjBlYjGRS4yc9qZ+huELTvmi8CFndPLB0+doF+Bj5WNb92GvuM1Jz59xdM2vS42sfeBVGSw9MDg/CJcQRUKu7ECPnrPezc0jsfjYguQinOxELon8OS0okt+G8L35ehpo+StsWP0NHQJPPF+LzFCPXB0vT0dqZ4eNGr0/GypUbseNg2mnryrGLfvgSOrqzTmefztp7cpjxtVfcIZZh4ZGfz8NJowohKC4Fi1cKTOJxKBgrwN7drY9977erej6xQkh6Dy17oaDhtPUTv3X+mANvrobXT2MBWiDBtvSXkhynUfC9V/v5rUf5ojZN3kwaSjMYlgGF5kQ0uOctOB3/MuAVZKiWAU+EaFLUyOWwbEUTNje149xZ9RhQmY/qQi8yOR2X/2wFuhIaivO8bO6kMlQUhVCU52M0+xVlLw53qti6px0rNx1iP79/NV64ay6ifjqskIPlEGMaCIfzkEzk2tcsX38f/o78XYVUTv5tLtU04neNp09+bBfRGHp6eVNEYwqqFzg3ncAiWjiPEy67hxbm1m4uldoFmg2Of3AXsumYKSnU4H5l2yImwEZMzyGRM/HD3y/G3rYc2roNNFTn4/G3mzlpeHB1GKeMLcWg+grOiJR9Ad6/RPMKodoKB63nTm9E85Es7npgMZ56pxXXX1aAnEFWSdQtD2LFldiwcf8Tl9365t89qfQPD6oc3rP+2drg1K+0Huo89Vs/+BP+XXLvD8ajsYFBNr2ce7K3rQUPvuS2GGdNLcPZU8tRV12KcDQMRWZ8mCZS1hA8sLQkvLYBKR7nk768ELGCJmBbi4ZcJu1uluBBJFaEnr5M8zuL1//+H13LxwbVo9Iw7x5NV1O3XX7+NGPSODox8O8QwjkJ9JE5iLxhZ/cxSJ7ms6eOLcFJU8aiqroEeflR+EMxjmcQ3YtOmNMZPzq9ZagZjnEQrWLYoELMGF3ET4sTckbxyReIYOO6bXf98O53mj+1Qkj8tVct8UjOA//zk8s46PP5ixt1aEF6sh1jGyPstAnFOGd6BfxeibcAQSXHJ2yU2m09DZ14aTah/C7yJjJ36CQqfjApyA9JV5Tl8VOZxKouKC6lQfzm/7n5QUq1/1A+0QqPNDfdNn5k/azrr55X98s/vILPW/iok+bIhX5ceaYFv6Rz8t2500oweGANDBaCrfahK8mQRzQuvx+Z7jZ0d6RQXBCGJ1QIK5eCzSkXBkRvHsxcArbag/zygcjojvX2onU3vt0OoiD9Q/nEYHJm90Nnp3P6s+d85U5pxYZ9+PxEwB9uGI550wdDDJXwcagsMo6dZHMaAn4Zei6Nn/9lPUJSDjdePQNrdvbh7kdXYNzAOK46fywK8xQ4ohcaUUkFd05DXW8oEkW8oh5Ll6y/e/pl87/zya7mE0qg/oqXwor++/l3XIJ4zI/PU3j2sVxUjY6t0ojUiz6oqQ4wrQdPLdyH5ev24przhuPAkQyu+emLmDyyEt+8eALWbW3BlbcuwsMvbIJkJ13eqqVBlASE4yXYsmXvpttuefqnn/RaPrFCSDYueOInAypi782/7WKEg15OVfjw5hY+9FeWhL957sMbPcefP3qTObuNN0pMVPhRWNExsWbLYdz1xHaIvny8v2oXRjQWoqq2EvOfWkW1jXPm9CrsaFVx3Z3v0hDKGTOkHI4cddF1ZqOoshEdXZm+V19ZfM07+3o/8pMY/0j+pSg5+Xurck+YpV87dfqo1xc/8e0BHR19/Cg5P31Fo02qNUyV1ykuYcaG0T8454NxTjjO8oqSrIHQLLLvkqjIXy/RAImznWSs2dyMI91ZPvD2KAxrt3dhzlcfx4adnXQp7LzvvQRVN3kV+8tvT2QlBQFoah+Y6EcgGEQqY9rvLFr/zR//edWaf2WNn2ogte6vl51UVdfw4pHVe+K7n90Ir8/LKZo5XYdHouG3gKymwa9IUI3+E039w2iv7PI4cnREjKaBAkPpKRHkDalAMF4LyUxCkmW8tmgbbrxnNaaOqcPCpduRF/Vj7KAijBlcxAdMqmphb0sP1m5rxYxx5bjpmhmAmYLi8SNc0ojnnl9yy5dvfvbn/+raPlUeHXvBY8tem3/xV0c0Vj4dH97u3fHCBxxIoplvivPI3Paf7rvdrtvxEoWhr/9wC/U3dAyEDj/HU0HO09ASrbjr6e0oLclHfbGCVEp13lvdxL598WhMGVODopgHvkAQHomipoFMuhQdvQPw1Nt70XmkGVUDhvJe5c231s7/8s3P3v5p1vaZRpav33Px1xoHVdzb8tZGce8LO46doFQkkbsD7T6fuHPFuMHTR4wdm/ohd75OJLgBFxahcHQZHCGKL//oZazd2Y2gT8aw+gLc+OVxKCkvQ9DrwCPoEOgHBIwMmC8OJ9fJJ3G9vRri8SDilUPw7qLVD8275sFr+S+vfAr5l4Lq38q86568b92Gg9cWnzpQbbxkOD+bQiwdOvlEDSC1+qQMUgt1uOQ6pAyiZx/FUqj7paKKHlM8PpwxtYrzO1JZYh4JKC2OoDhiIxwOQqSOWMsCcgCO2gOHeWE5MsoqSxGMV2PBgvfvm3fNg1//tMr4zAohufDGp/+ybMXeKyKjivomfGM0xIAI0XZxE1IAWQABR0HF08/xcpGzo4QWsiROoJEDEK0ktu/r4ljrfT86ifcmB1q63GOpmgZLTfH4QagXoV+iYCMSi0O3FPvl15bf/sXvPPENaqTxGeQzuczxcutVY6bMObn+8bBpVX/w4DaoLRnY9EsQDs11iZ7JoVgXXOr/aTpuJY6Dui+VomBcDRz4sf/AEVi6ivKqGvR2d8IfDKG4OA7LVCFwsi05pttJ5xeVoa3bUpe9s+o7V/33W3+3pf9fUQjJN88e3vCFObX31ubJp+5f2Iy2Ze2w6LfHJPfAn3tMlJ+AIb4SP4ZKXI+aC0pQNqUagpKPRDLHzTYUCXELISTO0OksDR2ipp/2EuBxEggV1qJpT0fTi6+8/+07HtuwEJ+TfK4K6RfvIz+bcfOgmuD3cTjlOfDmEeRa6IS4xRfkno+jo7MuY5AUU39pFYrG10BUCtw6RVB4DHJoQs9/8o+OfGuc7x4Mx6DbHqxdt+vFJx9/67vPru/9h93rf4JCuNx8yZAZU8cX3lEUFib1bU6gfVUKuQ4NJiOim4tg9Z8sxaAraxAfUgZBCHCyMP22CD9USmgcFX6yFx6JQfGFsWtXc+uSZbtuu/Hepfd/HEj8H6uQfvH//rphVwyuC30/qghVvTvSSK1T0dtO1SpzDwrCQcNl1SgcWw1BirpHwswMRMX9bQCf18vPzjQfySbWb2h67LlXVtz55pbcP/9tnv9QhXA5Z3xZ+cwpBTeUF8lfroh489RDOtpWJpFozkJ2GAZeNQCF4wfAQRCWnoE/QD8vmIMiK2g+1Jvcuafr6SVLNv/hvncOfZRv9f+qQo7K2ZMr6iYNi35jUG3w/KriWIXQa+HQhk7kjyhArKEQXo8PHn8IajaLAwfbu3c0df51/cbW+fe9s+/froj/FYUclTNHVZSOHx05t646emVZaXREaTws0LHRrh4Vbe2pTfsOJp5ZsGT7XxdtSXyewMt/rkKOE98Vpw0YP6gmdrokicKhQ10Lf/PinmUAPp/zY/9f8Jnl/wBkuF5w2nPptQAAAABJRU5ErkJggg==",
        "nissan": "data:image/png;base64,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"
};
    const cars={
        seal:{
            brand:"byd",name:'BYD SEAL Excellence AWD',paint:'#68bcd4',
            values:{capacity:82.5,mass:2185,volts:550.4,cd:.219,area:2.30},
            length:4800,height:1460,base:2920,rear:995,radius:350,
            note:'EU 2024. Listed capacity. Frontal area estimated.',
            url:'https://www.byd.com/content/dam/byd-site/hr/pdfs/seal/BYD_SEAL-0224-BPS-EN-V4-web.pdf',
            body:'M4 100L6 65L30 58Q90 52 158 17Q191 -3 262 3Q306 4 382 57Q478 66 495 89L498 119L484 131L30 133L3 116Z',
            glass:'M88 53Q183 1 244 8Q297 8 364 57L155 57Z',
            trim:'M145 100Q236 127 345 83Q280 121 154 122Z M463 91L486 97L477 120Z',
            light:'M423 70L485 81L491 89L455 84Z',tail:'M5 69L83 68L34 76L6 78Z',pillar:237
        },
        i4:{
            brand:"bmw",name:'BMW i4 eDrive40',paint:'#518de7',
            values:{capacity:80.7,mass:2050,volts:398.5,cd:.24,area:2.31},
            length:4783,height:1448,base:2856,rear:1050,radius:340,
            note:'June 2021. Net capacity and DIN mass.',
            url:'https://www.press.bmwgroup.com/mexico/article/attachment/T0334074ES/480974',
            body:'M3 103L7 59L58 52Q92 43 150 12Q177 0 248 2Q285 2 361 57Q456 62 492 78L498 99L494 132L38 132L2 120Z',
            glass:'M101 40Q164 3 239 7Q280 7 348 58L121 56L130 49Z',
            trim:'M157 123L341 104L354 119L323 126Z M450 104L479 96L464 124Z M488 92L499 87L495 121Z',
            light:'M435 73L492 80L485 90L453 85Z',tail:'M7 65L72 65L57 75L9 80Z',pillar:225
        },
        eqs:{
            brand:"mercedes-benz",name:'Mercedes-Benz EQS 450+',paint:'#c2cedf',
            values:{capacity:107.8,mass:2405,volts:400,cd:.20,area:2.51},
            length:5216,height:1512,base:3210,rear:1091,radius:365,
            note:'2021. Net capacity and DIN mass. Best Cd, reference frontal area and assumed 400 V.',
            url:'https://group.mercedes-benz.com/documents/sustainability/product/mercedes-benz-environmental-check-mb-eqs.pdf',
            body:'M3 102L8 66Q56 57 116 28C205 -15 294 -6 385 50Q483 66 498 96L495 120L468 133L36 133L5 116Z',
            glass:'M76 56C164 -7 278 -12 374 56Q205 68 76 56Z',
            trim:'M149 125Q257 116 364 123L347 128H160Z M457 102L490 98L478 120H466Z',
            light:'M430 69Q472 72 491 89L462 85Z',tail:'M7 72L69 68L42 78L6 82Z',pillar:232
        },
        taycan:{
            brand:"porsche",name:'Porsche Taycan 4S',paint:'#ec6068',
            values:{capacity:82.3,mass:2170,volts:800,cd:.22,area:2.33},
            length:4963,height:1379,base:2900,rear:1080,radius:355,
            note:'EU 2024. Standard battery, net capacity and DIN mass.',
            url:'https://newsroom.porsche.com/dam/jcr%3A6f919575-99ea-4d5d-8063-dc466e7dfd87/pag-taycan-4s-td-en.pdf.PDF',
            body:'M4 96L11 62C103 53 119 2 223 2Q278 0 358 60Q412 47 477 80L496 98L499 126L457 133L36 133L4 114Z',
            glass:'M89 56Q162 5 222 8Q271 6 344 60Q174 66 89 56Z',
            trim:'M152 116Q258 128 349 103L334 127H155Z M339 76L361 72L345 102Z M454 91L476 94L465 121Z M481 113L497 106L499 125H478Z',
            light:'M431 70Q470 72 483 89L456 84Z',tail:'M9 67L85 63L67 69L7 74Z',pillar:216
        },
        leaf:{
            brand:"nissan",name:'Nissan LEAF Acenta',paint:'#f3f6fd',
            values:{capacity:39,mass:1518,volts:350,cd:.28,area:2.30},
            length:4490,height:1530,base:2700,rear:785,radius:320,
            note:'UK 39 kWh usable. Minimum kerb mass. US reference Cd and estimated frontal area.',
            url:'https://www.nissan.co.uk/content/dam/Nissan/gb/brochures/Vehicles/Nissan_Leaf_UK.pdf',
            body:'M3 110L7 67L51 16L40 11Q144 -3 234 4Q270 5 365 61L448 73L492 94L498 124L477 134L23 134L2 121Z',
            glass:'M18 57L58 16Q151 1 229 10Q261 11 351 61L117 53L69 43Z',
            trim:'M46 17L40 11L110 6L103 16Z M57 15L93 13L119 54L72 44Z M129 126L330 115L315 130H132Z M460 106L494 103L489 124Z',
            light:'M397 69L454 76L483 92L437 86Z',tail:'M6 68L48 29L40 59L66 64L8 80Z',pillar:201
        }
    };
    let current=cars.taycan, rendered=null, pixelsPerMeter=1, tireRadius=1;
    function calibrate(){
        const width=parseFloat(getComputedStyle(vehicle).width);
        if(!width)return;
        pixelsPerMeter=1000*width/current.length;
        tireRadius=current.radius/1000;
        roadPlane.style.setProperty('--lane',9*pixelsPerMeter+'px');
        roadPlane.style.setProperty('--post',15*pixelsPerMeter+'px');
    }
    function advance(speed,seconds){
        // The ground speed drives the road, even when wind changes air speed.
        meters+=speed/3.6*seconds;
        track.style.transform='translate3d('+(-(meters%9)*pixelsPerMeter)+'px,0,0)';
        posts.style.transform='translate3d('+(-(meters%15)*pixelsPerMeter)+'px,0,0)';
        trees.style.transform='translate3d('+(-(meters*pixelsPerMeter*.145%540))+'px,0,0)';
        const radians=meters/tireRadius;
        const blur=clamp((speed-45)/100,0,1);
        for(const wheel of wheels){
            wheel.style.transform='rotate('+radians+'rad)';
            wheel.style.strokeDasharray=(13+blur*5)+' '+(6-blur*5);
        }
    }

    let wheels = [];

    let result;
    let peak = null;

    // Tab changes only switch views. All inputs share the same simulation.
    let view='Car', baseline=null;
    const tabs=['Car','Road','Battery','Drive'];
    const parts=Array.from({length:16},()=>get('cells').appendChild(document.createElement('span')));
    const chargeSlider=get('charge');
    const home=chargeSlider.parentElement;
    function activate(key){
        if(view==='Drive' && key!=='Drive')trip.running=false;
        view=key;
        if(key==='Drive')Object.assign(state,target);
        get('ev').classList.toggle('inTrip',key==='Drive');
        get('liveFooter').hidden=key==='Drive';
        get('trip').hidden=key!=='Drive';
        $('.summary').hidden=key==='Drive';

        get('save').hidden=key==='Drive';
        get('estLabel').textContent=key==='Drive'?'Ground speed':'Estimated range';
        for(const name of tabs){
            const active=name===key;
            get('tab'+name).setAttribute('aria-selected',String(active));
            get('tab'+name).tabIndex=active?0:-1;
            get('panel'+name).hidden=!active;
        }
        if(key==='Battery')get('batteryCharge').append(chargeSlider);
        else home.insertBefore(chargeSlider,get('advanced'));
        $('.electrical').hidden=key!=='Battery';
        get('rangePlot').hidden=key==='Battery'||key==='Drive';
        get('forces').hidden=key==='Battery'||key==='Drive';
        if(key!=='Battery')resize();
        dirty=true;
    }
    tabs.forEach((name,i)=>{
        const tab=get('tab'+name);
        tab.onclick=()=>activate(name);
        tab.onkeydown=e=>{
            if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;
            e.preventDefault();
            const next=e.key==='Home'?0:e.key==='End'?3:(i+(e.key==='ArrowLeft'?3:1))%4;
            activate(tabs[next]);
            get('tab'+tabs[next]).focus();
        };
    });
    function apply(values){
        for(const [key,value] of Object.entries(values)){
            const field=inputs[key]||get(key);
            field.value=value;
            field.oninput();
        }
    }
    const presets={
        flat:{angle:0,temp:20,wind:0},
        climb:{angle:5,temp:18,wind:12},
        cold:{angle:0,temp:-10,wind:25}
    };
    for(const [id,values] of Object.entries(presets)){
        get(id).onclick=()=>{if('wind' in values)direction(-1);apply(values)};
    }
    get('optimal').onclick=()=>{
        const best=simulate(target).best;
        if(best)apply({speed:best.v});
    };
    get('save').onclick=()=>{
        baseline=baseline===null?simulate(target).now.km:null;
        dirty=true;
    };
    controls.push(()=>{baseline=null});
    const forces=['Air drag','Rolling resistance','Slope'];
    get('bars').innerHTML=forces.map((label,i)=>'<div>'+label+'<b id="force'+i+'"></b><span><u id="bar'+i+'"></u></span></div>').join('');
    const carObserver=new ResizeObserver(calibrate);
    carObserver.observe(vehicle);
    function updateCar(){
        if(rendered===current)return;
        const c=current, scale=500/c.length, h=c.height*scale, r=c.radius*scale;
        const axles=[c.rear*scale,(c.rear+c.base)*scale];
        const wheel=x=>`<g transform="translate(${x} ${h-r}) scale(${r/40})">
            <path d="M-44 0A44 44 0 0 1 44 0" stroke="#101621" stroke-width="9" fill="none"/>
            <circle r="40" fill="#10131b"/><circle r="30" fill="#283241" stroke="#c0c8d3" stroke-width="2"/>
            <circle r="23" stroke="#161a24" stroke-width="7" fill="#737d89"/>
            <circle class="rim" r="18" stroke="#ced7df" stroke-width="19" fill="none"/>
            <circle r="9" fill="#242d39" stroke="#b4c7d5" stroke-width="2"/></g>`;
        const badge=get('autoLogo');
        badge.dataset.brand=c.brand;
        badge.alt=c.name.split(' ')[0]+' logo';
        badge.src=logos[c.brand];
        vehicle.setAttribute('viewBox','0 0 500 '+h);
        vehicle.setAttribute('aria-label',c.name+' side view');
        vehicle.style.width='min(49%,'+c.length*.061+'px)';
        vehicle.innerHTML=`<defs>
            <linearGradient id="evFinish" x2="0" y2="1">
            <stop stop-color="#fff"/><stop offset=".14" stop-color="#fff" stop-opacity=".1"/>
            <stop offset=".45" stop-color="#fff" stop-opacity=".48"/><stop offset=".52" stop-color="#263042" stop-opacity=".08"/>
            <stop offset=".8" stop-color="#111b31" stop-opacity=".53"/><stop offset=".94" stop-color="#15182a" stop-opacity=".15"/>
            <stop offset="1" stop-color="#080e1b" stop-opacity=".8"/></linearGradient>
            <linearGradient id="evGlass" x2=".3" y2="1"><stop stop-color="#7797b0"/><stop offset=".5" stop-color="#283c50"/><stop offset="1" stop-color="#0b1523"/></linearGradient>
            <clipPath id="evWindow"><path d="${c.glass}"/></clipPath>
            </defs>
            <ellipse cx="251" cy="${h-5}" rx="220" ry="5" fill="#080e1b" opacity=".52"/>
            <g transform="scale(1 ${h/150})">
            <path d="${c.body}" fill="${c.paint}" stroke="#182235"/>
            <path d="${c.body}" fill="url(#evFinish)"/>
            <path d="${c.glass}" fill="url(#evGlass)" stroke="#111c29" stroke-width="4"/>
            <path clip-path="url(#evWindow)" d="M${c.pillar} 9l-9 49M${c.pillar-74} 10l-27 43" stroke="#101722" stroke-width="8"/>
            <path d="M${c.pillar-8} 58q-5 38 0 63M135 56l24 64H323Q342 86 328 59" fill="none" stroke="#132335" opacity=".56"/>
            <path d="M155 70h22M${c.pillar+4} 70h22" stroke="#253243" stroke-width="4" stroke-linecap="round"/>
            <path d="M22 83Q190 65 402 74" stroke="white" stroke-opacity=".34" stroke-width="2" fill="none"/>
            <path d="${c.trim}" fill="#111c2a" opacity=".88"/>
            <path d="${c.tail}" fill="#ff344e" stroke="#862241"/>
            <path d="${c.light}" fill="#efffff" stroke="#77ccef"/>
            <path d="M328 62L306 54Q300 44 321 46L332 61Z" fill="#182132" stroke="${c.paint}" stroke-width="2"/>
            </g>${axles.map(wheel).join('')}`;
        wheels=vehicle.querySelectorAll('.rim');
        rendered=c;
        calibrate();
    }
    let lastChart=-Infinity;
    function feedback(s,r){
        flow(s,r.now,s.pct);
        updateCar();
        const n=r.now;
        const f=[n.drag,n.rolling,n.slope];
        const sum=f.reduce((total,x)=>total+Math.abs(x),0)||1;
        f.forEach((x,i)=>{
            write('force'+i,Math.round(x)+' N');
            const bar=get('bar'+i);
            bar.style.width=100*Math.abs(x)/sum+'%';
            bar.style.setProperty('--bar',x<0?'#85e9bc':['#80cfff','#bdacfa','#ffbc78'][i]);
        });
        for(const [id,val] of Object.entries(presets)){
            const active=Object.entries(val).every(([k,v])=>target[k]===v)&&(!val.wind||target.direction===-1);
            get(id).setAttribute('aria-pressed',String(active));
        }
        get('optimal').disabled=!r.best;
        get('save').disabled=baseline===null&&n.km===null;
        if(n.invalid)write('range','Power limit exceeded');
        if(n.km===null&&!n.invalid)write('range','No net discharge');
        write('save',baseline===null?'Set baseline':'Clear baseline');
        get('delta').hidden=baseline===null;
        if(baseline!==null){
            const d=n.km-baseline;
            write('delta',n.km===null?'No comparison':(d>0?'+':'')+fmt(d)+' km vs '+fmt(baseline)+' km');
            get('delta').style.color=d<0?'#ffc294':'#97ebce';
        }
        write('chargeText',Math.round(s.pct)+'%');
        get('cells').style.setProperty('--fill',s.pct<=15?'#ffae79':'#95edbf');
        parts.forEach((el,i)=>el.style.setProperty('--charge',clamp(s.pct*16-i*100,0,100)+'%'));
        if(view==='Battery'&&(performance.now()-lastChart>54||Object.keys(target).every(k=>target[k]===s[k]))){showCircuit(s,r);lastChart=performance.now()}
    }
    const buttons=new Map();
    function custom(){
        const changed=Object.entries(current.values).some(([key,value])=>target[key]!==value);
        get('edition').textContent=(changed?'Modified settings. ':'')+current.note;
    }
    function selectCar(car){
        current=car;
        apply(car.values);
        for(const [model,button] of buttons)button.setAttribute('aria-pressed',String(model===car));
        get('source').href=car.url;
        custom();
        updateCar();
    }
    for(const car of Object.values(cars)){
        const button=document.createElement('button');
        button.type='button';
        button.style.setProperty('--paint',car.paint);
        button.innerHTML=`<span>${car.name}</span><small>${car.values.capacity} kWh</small>`;
        button.onclick=()=>selectCar(car);
        buttons.set(car,button);
        get('garage').append(button);
    }
    for(const el of [get('capacity'),get('mass'),inputs.area,inputs.cd,inputs.volts]){
        el.addEventListener('input',custom);
        el.addEventListener('change',custom);
    }
    for(const id of ['pack400','pack800'])get(id).addEventListener('click',custom);
    selectCar(cars.taycan);
    Object.assign(state,target);

    // Sky and precipitation are presentation layers, independent of manual driving inputs.
    let place=null, precipitation='off', weatherTimer, request, version=0;
    const land=$('.land'), rain=get('precip'), brush=rain.getContext('2d');
    const particles=Array.from({length:115},()=>[Math.random(),Math.random(),.45+Math.random()*.55]);
    function sky(){
        const date=new Date(), hour=date.getHours()+date.getMinutes()/60;
        let rise=6,set=18;
        if(place){
            // Approximate solar altitude at sunrise, with standard atmospheric refraction.
            const rad=Math.PI/180,lat=place.lat*rad;
            const day=(Date.UTC(date.getFullYear(),date.getMonth(),date.getDate())-Date.UTC(date.getFullYear(),0,0))/86400000;
            const dec=23.44*rad*Math.sin(2*Math.PI*(day-81)/365.24);
            const b=2*Math.PI*(day-81)/364;
            const correction=9.87*Math.sin(2*b)-7.53*Math.cos(b)-1.5*Math.sin(b);
            const noon=12-date.getTimezoneOffset()/60-place.lon/15-correction/60;
            const half=Math.acos(clamp((Math.sin(-.833*rad)-Math.sin(lat)*Math.sin(dec))/(Math.cos(lat)*Math.cos(dec)),-1,1))/(15*rad);
            rise=noon-half;set=noon+half;
        }
        const light=(hour-rise+24)%24;
        const t=get('period').value;
        const phase=t!=='auto'?t:Math.min(light,24-light)<.65?'dawn':
            Math.abs(light-(set-rise))<.65?'dusk':light<set-rise?'day':'night';
        land.dataset.light=phase;
        get('skyLabel').textContent=(t==='auto'?date.toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'})+' · ':'')+
            ({dawn:'Sunrise',day:'Day',night:'Night',dusk:'Sunset'})[phase]+
            (precipitation==='rain'?' · Rain':precipitation==='snow'?' · Snow':'');
        $('.sun').style.left=(phase==='dawn'?24:phase==='dusk'?81:phase==='night'?65:25+48*(t==='auto'?clamp(light/(set-rise||1),0,1):.7))+'%';
    }
    get('clockOn').onchange=()=>{get('period').value=get('clockOn').checked?'auto':'day';sky()};
    get('period').onchange=()=>{get('clockOn').checked=get('period').value==='auto';sky()};
    const clockTimer=setInterval(sky,60000);
    function weatherFrame(dt){
        if(precipitation==='off')return;
        const w=rain.clientWidth,h=rain.clientHeight;
        if(!w||!h)return;
        if(rain.width!==w||rain.height!==h){rain.width=w;rain.height=h}
        brush.clearRect(0,0,w,h);
        const snow=precipitation==='snow';
        brush.beginPath();
        for(const p of particles){
            p[1]=(p[1]+dt*(snow?.00033:.0026)*p[2])%1;
            p[0]=(p[0]+1-dt*(snow?.027:.16)*p[2]/w)%1;
            const x=w*p[0],y=h*p[1];
            brush.moveTo(x,y);
            if(snow)brush.arc(x,y,p[2]*2.3,0,2*Math.PI);
            else brush.lineTo(x-3,y+11*p[2]);
        }
        if(snow){brush.fillStyle='#f5fbffcb';brush.fill()}
        else{brush.strokeStyle='#cfeaff85';brush.stroke()}
    }
    function showWeather(kind,message){
        precipitation=kind;
        rain.hidden=kind==='off';
        get('report').textContent=message;
        sky();weatherFrame(0);
    }
    function stopWeather(){version++;clearTimeout(weatherTimer);request?.abort()}
    async function forecast(){
        stopWeather();
        const current=version;
        if(!place){showWeather('off','Choose Beirut or use your location first.');return}
        const controller=new AbortController();
        request=controller;
        const timeout=setTimeout(()=>controller.abort(),10000);
        showWeather('off','Checking '+place.label+'…');
        try{
            const response=await fetch('https://api.open-meteo.com/v1/forecast?latitude='+place.lat+'&longitude='+place.lon+'&current=weather_code,rain,showers,snowfall&timeformat=unixtime',{signal:controller.signal,referrerPolicy:'no-referrer'});
            if(!response.ok)throw Error();
            const {current:c}=await response.json();
            if(current!==version)return;
            if(!Number.isFinite(c.weather_code)||!Number.isFinite(c.time))throw Error();
            const kind=c.snowfall>0||[71,73,75,77,85,86].includes(c.weather_code)?'snow':
                c.rain>0||c.showers>0||[51,53,55,56,57,61,63,65,66,67,80,81,82,95,96,99].includes(c.weather_code)?'rain':'off';
            showWeather(kind,place.label+' · '+(kind==='off'?'No precipitation':kind)+' · '+new Date(c.time*1000).toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'}));
        }catch{
            if(current===version)showWeather('off','Live weather unavailable. Use a preview or retry.');
        }finally{
            clearTimeout(timeout);
            if(current===version)weatherTimer=setTimeout(forecast,900000);
        }
    }
    get('wx').onchange=()=>{
        stopWeather();
        const choice=get('wx').value;
        if(choice==='auto')forecast();
        else showWeather(choice,choice==='off'?'Precipitation off':'Preview only');
    };
    get('beirut').onclick=()=>{
        place={lat:33.89,lon:35.5,label:'Beirut'};
        get('wx').value='auto';forecast();
    };
    get('here').onclick=()=>{
        stopWeather();
        const active=version;
        showWeather('off','Waiting for location permission…');
        const fail=()=>{if(active===version){get('wx').value='off';showWeather('off','Location unavailable. Try Beirut or a preview.')}};
        if(!navigator.geolocation)return fail();
        navigator.geolocation.getCurrentPosition(({coords})=>{
            if(active!==version)return;
            place={lat:+coords.latitude.toFixed(2),lon:+coords.longitude.toFixed(2),label:'Local weather'};
            get('wx').value='auto';forecast();
        },fail,{timeout:12000,maximumAge:900000,enableHighAccuracy:false});
    };
    showWeather('off','Clock uses approximate 06:00 / 18:00 transitions until you select a location.');

    function flow(s,n,pct){
        const block=get('flow');
        const charge=n.power<0, reverse=n.wheels<0;
        const heat=n.heat||0;
        block.classList.toggle('reverse',reverse);
        block.classList.toggle('recover',charge);
        block.classList.toggle('idle',!!n.invalid||Math.abs(n.wheels)<1);
        block.style.setProperty('--pace',clamp(1.4-Math.log1p(Math.abs(n.wheels)/3000)*.24,.32,1.4)+'s');
        block.style.setProperty('--soc',clamp(pct,0,100)+'%');
        write('flowState',n.invalid?'Power unavailable':charge?'Charging · regen':reverse?'Braking':'Discharging');
        write('flowPack',n.invalid?'—':Math.abs(n.power).toFixed(2)+' kW');
        write('flowWheel',n.invalid?'—':(Math.abs(n.wheels)/1000).toFixed(2)+' kW');
        write('auxW','Auxiliaries '+Math.round(s.aux)+' W');
        write('motorW',n.invalid?'—':'Drive / brake loss '+Math.round(Math.abs(n.load-s.aux-n.wheels))+' W');
        write('heatW',n.invalid?'—':'Battery heat '+heat.toFixed(1)+' W');
    }
    // Fixed steps integrate mechanical power over time. Distance is in metres and time is in seconds.
    function newTrip(s){
        const energy=s.capacity*s.pct/100;
        return {energy,initial:energy,v:0,x:0,seconds:0,recovery:0,done:false,running:false,brake:false,acc:0,status:'Ready'};
    }
    function integrate(t,s,dt){
        if(t.done||dt<=0)return;
        const angle=s.angle;
        const goal=t.brake?0:s.speed/3.6;
        const next=clamp(goal,Math.max(0,t.v-s.decel*dt),t.v+s.accel*dt);
        const dx=(t.v+next)*.5*dt;
        const speed=dx/dt;
        const acc=(next-t.v)/dt;
        const ix=30+angle*2;
        const air=speed-s.direction*s.wind/3.6;
        const drag=.5*sample(model.air,s.temp+20)*s.area*s.cd*air*Math.abs(air);
        const road=s.mass*(s.rr*sample(model.roll,ix)+sample(model.slope,ix));
        // m*a*v accounts for the change in kinetic energy even at the first step from rest.
        const wheels=(road+drag+s.mass*acc)*speed;
        const r=s.milli*s.include/1000;
        let load=(wheels>=0?wheels*100/s.eff:wheels*s.regen/100)+s.aux;
        if(load<0){
            // Limit charging to the energy the battery can accept this step.
            const allowed=Math.max(0,s.capacity-t.energy)*3600000/dt;
            load=Math.max(load,-allowed-r*(allowed/s.volts)**2);
        }
        const battery=circuit(load,s.volts,r,Math.max(speed*3.6,.001),t.energy);
        if(battery.invalid||battery.power*dt/3600>t.energy+1e-10){
            t.status=battery.invalid?'Power limit exceeded':'Battery empty';
            t.running=false;t.done=true;t.n=null;return;
        }
        t.n={...battery,load,wheels};
        const change=battery.power*dt/3600;
        t.recovery+=Math.max(0,-change);
        t.energy=clamp(t.energy-change,0,s.capacity);
        t.seconds+=dt;t.x+=dx;t.v=next;t.acc=acc;t.angle=angle;
        t.status=next===0?'Stopped':acc>.01?'Accelerating':acc<-.01?'Braking':'Cruising';
    }

    let trip=newTrip(target),lastPaint=0,carry=0,tripKey='';
    slider('pedals','accel','Acceleration',.5,4,.1,1.8,' m/s²',1);
    slider('pedals','decel','Braking',.5,5,.1,2.5,' m/s²',1);
    function signature(){
        const {speed,...rest}=target;
        return JSON.stringify(rest);
    }
    function rewind(){
        trip=newTrip(target);carry=0;tripKey=signature();dirty=true;
    }
    get('restart').onclick=rewind;
    for(const id of ['accel','decel'])inputs[id].addEventListener('input',rewind);
    get('startTrip').onclick=()=>{
        if(trip.done)rewind();
        trip.running=!trip.running;dirty=true;
    };
    get('go').onclick=()=>{if(trip.done)rewind();trip.brake=false;trip.running=true;dirty=true};
    get('brake').onclick=()=>{trip.brake=true;dirty=true};
    controls.push(()=>{selectCar(cars.taycan);rewind();get('rate').value='1';stopWeather();place=null;
        get('wx').value='off';get('period').value='auto';get('clockOn').checked=true;showWeather('off','Precipitation off')});
    rewind();
    function resumeClock(){last=0}
    document.addEventListener('visibilitychange',resumeClock);
    function driveFrame(time,elapsed){
        if(signature()!==tripKey)rewind();
        const t=trip,s=target;
        get('ev').classList.toggle('waiting',!t.running);
        let wasRunning=t.running;
        if(t.running){
            carry+=Math.min(elapsed,2000)*Number(get('rate').value)/1000;
            while(carry>=1/30&&t.running){integrate(t,s,1/30);carry-=1/30}
        }
        if(!paused&&elapsed<500&&t.running)advance(t.v*3.6,elapsed/1000);
        if(!dirty&&(!wasRunning||(t.running&&time-lastPaint<50)))return;
        dirty=false;lastPaint=time;
        const angle=t.angle??s.angle;
        const pct=100*t.energy/s.capacity;
        const n=t.n||{power:0,load:0,wheels:0,heat:0};
        updateCar();
        flow(t.n?s:{...s,aux:0},n,pct);
        if(!t.n)write('flowState','Idle');else if(!t.running)write('flowState','Paused');
        write('range',fmt(t.v*3.6)+' <em>km/h</em>');
        write('compare',fmt(pct)+'% · '+fmt(t.energy)+' kWh remaining');
        showConditions(s);
        get('delta').hidden=true;
        roadPlane.style.transform='rotate('+(-angle)+'deg)';
        $('.hero').style.setProperty('--sky',color(s.temp,.4));
        write('startTrip',t.running?'Pause drive':t.done?'Drive again':t.seconds?'Resume drive':'Start drive');
        write('tripStatus',!t.running&&!t.done&&t.seconds?'Paused':t.status);
        write('elapsed',Math.floor(t.seconds/60)+':'+String(Math.floor(t.seconds%60)).padStart(2,'0'));
        write('travel',(t.x/1000).toFixed(3)+' km');
        write('soc',pct.toFixed(2)+'%');
        write('used',(t.initial-t.energy).toFixed(3)+' kWh');
        write('recovered',Math.round(t.recovery*1000)+' Wh');
        write('liveStep','Manual &middot; '+(t.done?0:t.acc).toFixed(1)+' m/s² · '+n.power.toFixed(2)+' kW');
    }

    activate('Car');
    function tick(time) {

        const elapsed = last ? time - last : 0;
        const dt = Math.min(50,elapsed);

        last = time;

        const t = paused
            ? 1
            : 1 - Math.exp(-dt / 80);

        let moving = false;

        if(!paused&&elapsed<500)weatherFrame(dt);
        if(view==='Drive'){
            if(dirty || (!paused && state.wind))animateWind(paused ? 0 : dt);
            driveFrame(time,elapsed);
            frame=requestAnimationFrame(tick);
            return;
        }
        // Smoothly approach new slider values.

        for (const key of Object.keys(target)) {

            if (state[key] === target[key]) {
                continue;
            }

            const next = lerp(
                state[key],
                target[key],
                t
            );

            state[key] =
                Math.abs(next - target[key]) < 0.00001
                ? target[key]
                : next;

            moving = true;
        }

        if (
            moving ||
            dirty ||
            (!paused && state.wind)
        ) {

            animateWind(paused ? 0 : dt);
        }

        if (moving || !result) {

            result = simulate(state);
        }

        if (moving || dirty) {

            display(state, result);
            feedback(state,result);

            scale = Math.max(
                0.00001,
                result.high.km * 1.03
            );

            // Smooth movement of the green diamond.

            if (result.best) {

                const v = peak && result.line[Math.floor(peak.v)-1].km!==null && result.line[Math.ceil(peak.v)-1].km!==null
                    ? lerp(peak.v, result.best.v, t)
                    : result.best.v;

                const u =
                    Math.abs(v - result.best.v) < 0.01
                    ? result.best.v
                    : v;

                peak = {
                    v: u,

                    km: lerp(
                        result.line[Math.floor(u) - 1].km,
                        result.line[Math.ceil(u) - 1].km,
                        u % 1
                    )
                };

            } else {

                peak = null;
            }

            if(view!=='Battery')graph(result, peak, result.now);

            dirty = !!peak && peak.v !== result.best.v;
        }

        // Skip gaps after a background tab resumes.
        if (!paused && elapsed < 500) advance(state.speed,elapsed/1000);

        frame = requestAnimationFrame(tick);
    }

    frame = requestAnimationFrame(tick);

    return () => {

        cancelAnimationFrame(frame);

        document.removeEventListener('visibilitychange',resumeClock);
        clearInterval(clockTimer);stopWeather();
        carObserver.disconnect();
        observer.disconnect();
    };
}

"""

# ==========================================
# CONNECT THE DASHBOARD TO STREAMLIT
# ==========================================

dashboard = st.components.v2.component(
    "ev_dashboard",
    html=HTML,
    css=CSS,
    js=JS
)

dashboard(data=model, key="ev")