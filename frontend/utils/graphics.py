"""Bespoke SVG illustrations and 60fps HTML5 Canvas graphics for MindCare AI."""


SUNRISE_LANDSCAPE_SVG = """
<svg viewBox="0 0 420 270" width="100%" height="235" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="irisAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#F4E7CF" stop-opacity="0.98"/>
      <stop offset="55%" stop-color="#B9D5C2" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#286B5D" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hillBack" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4B907C" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#173F37" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="hillFront" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#75A88A"/>
      <stop offset="100%" stop-color="#286B5D"/>
    </linearGradient>
  </defs>

  <circle cx="210" cy="116" r="96" fill="url(#irisAura)">
    <animate attributeName="r" values="90;106;90" dur="7s" repeatCount="indefinite"/>
  </circle>
  <circle cx="210" cy="116" r="42" fill="#F4E7CF" opacity="0.98"/>
  <circle cx="210" cy="116" r="64" fill="none" stroke="rgba(244,231,207,0.45)" stroke-width="1.5" stroke-dasharray="5 6">
    <animateTransform attributeName="transform" type="rotate" from="0 210 116" to="360 210 116" dur="40s" repeatCount="indefinite"/>
  </circle>

  <path d="M0 185 Q105 130 220 172 T420 158 L420 270 L0 270 Z" fill="url(#hillBack)"/>
  <path d="M0 210 Q140 165 265 205 T420 190 L420 270 L0 270 Z" fill="url(#hillFront)"/>

  <path d="M40 192 Q130 182 210 192 T380 188" fill="none" stroke="rgba(255,255,255,0.42)" stroke-width="3" stroke-linecap="round">
    <animate attributeName="d" values="M40 192 Q130 182 210 192 T380 188; M40 195 Q130 202 210 190 T380 194; M40 192 Q130 182 210 192 T380 188" dur="8s" repeatCount="indefinite"/>
  </path>
  <circle cx="95" cy="72" r="2.3" fill="#E0E7FF" opacity="0.8">
    <animate attributeName="opacity" values="0.3;0.95;0.3" dur="4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="330" cy="60" r="2.6" fill="#CCFBF1" opacity="0.7">
    <animate attributeName="opacity" values="0.85;0.25;0.85" dur="5s" repeatCount="indefinite"/>
  </circle>
</svg>
"""


SAFETY_PIPELINE_SVG = """
<svg viewBox="0 0 880 230" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#FFFFFF; border-radius:20px; border:1px solid #E2E8F0; padding:10px;">
  <defs>
    <marker id="arrowIris" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
      <path d="M0,0 L0,6 L9,3 z" fill="#286B5D"/>
    </marker>
    <marker id="arrowRed" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
      <path d="M0,0 L0,6 L9,3 z" fill="#DC2626"/>
    </marker>
  </defs>

  <rect x="20" y="82" width="135" height="62" rx="16" fill="#F8FAFC" stroke="#94A3B8" stroke-width="2"/>
  <text x="87" y="109" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="700" fill="#0F172A">User Message</text>
  <text x="87" y="128" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="11" fill="#475569">EN / HI / Hinglish</text>

  <line x1="155" y1="113" x2="195" y2="113" stroke="#286B5D" stroke-width="2.5" marker-end="url(#arrowIris)"/>

  <rect x="200" y="68" width="190" height="90" rx="18" fill="#DCEDE5" stroke="#4B907C" stroke-width="2.5"/>
  <text x="295" y="96" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="800" fill="#1D5A4D">Deterministic</text>
  <text x="295" y="114" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="800" fill="#1D5A4D">Safety Screen</text>
  <text x="295" y="136" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="11" fill="#315247">Regex + ML + Non-Overridable</text>

  <path d="M390 92 L455 50" stroke="#DC2626" stroke-width="2.5" marker-end="url(#arrowRed)"/>
  <rect x="462" y="18" width="388" height="62" rx="16" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
  <text x="656" y="44" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="800" fill="#991B1B">🚨 Crisis Safety Agent (Bypasses LLM Chat)</text>
  <text x="656" y="64" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="11" fill="#B91C1C">Static Fallback + Tele-MANAS 14416 / 112 + Human Support Service</text>

  <path d="M390 134 L455 170" stroke="#286B5D" stroke-width="2.5" marker-end="url(#arrowIris)"/>
  <rect x="462" y="138" width="388" height="72" rx="16" fill="#EAF3EE" stroke="#7BAA91" stroke-width="2"/>
  <text x="656" y="165" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="800" fill="#1D5A4D">LangGraph Multi-Agent Orchestrator</text>
  <text x="656" y="187" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="11" fill="#315247">Emotion Agent → Consensual Memory → Empathy Agent → Wellness Agent</text>
</svg>
"""


BREATH_CANVAS_HTML = """
<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Plus+Jakarta+Sans:wght@500;600;700&display=swap" rel="stylesheet">
<style>
  body { margin: 0; background: transparent; display: flex; justify-content: center; font-family: 'Plus Jakarta Sans', sans-serif; }
  .wrap {
    width: 96%; max-width: 760px; background: linear-gradient(145deg, #FFFFFF, #F4F7F1);
    border: 1.5px solid #DCE6DE; border-radius: 26px; padding: 28px 24px;
    display: flex; flex-direction: column; align-items: center;
    box-shadow: 0 20px 44px -20px rgba(27,62,51,0.28);
  }
  .modes { display: flex; gap: 8px; flex-wrap: wrap; justify-content: center; margin-bottom: 14px; }
  .pill {
    background: #FFFFFF; border: 1.5px solid #CBD5E1; color: #1E293B;
    padding: 7px 15px; border-radius: 999px; font-size: 0.84rem; font-weight: 700; cursor: pointer;
    transition: all 0.2s ease;
  }
  .pill.active { background: linear-gradient(135deg, #286B5D, #4B907C); color: #FFFFFF; border-color: transparent; box-shadow: 0 6px 14px rgba(40,107,93,0.24); }
  canvas { display: block; margin: 6px 0; }
  .phase { font-family: 'Fraunces', serif; font-size: 1.9rem; font-weight: 700; color: #0F172A; margin: 4px 0 2px 0; text-align: center; }
  .meta { font-size: 0.96rem; color: #286B5D; font-weight: 700; margin-bottom: 16px; }
  .controls { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; }
  .btn-main {
    background: linear-gradient(135deg, #286B5D, #4B907C); color: #FFFFFF; border: none;
    padding: 11px 28px; border-radius: 999px; font-weight: 700; font-size: 0.95rem; cursor: pointer;
    box-shadow: 0 8px 18px rgba(40,107,93,0.24);
  }
  .btn-soft {
    background: #FFFFFF; color: #1E293B; border: 1.5px solid #CBD5E1;
    padding: 10px 20px; border-radius: 999px; font-weight: 700; font-size: 0.9rem; cursor: pointer;
  }
</style>
</head>
<body>
<div class="wrap">
  <div class="modes">
    <button class="pill active" onclick="setMode('box', this)">Box Breathing (4-4-4-4)</button>
    <button class="pill" onclick="setMode('sleep', this)">Deep Release (4-7-8)</button>
    <button class="pill" onclick="setMode('coherent', this)">Heart Coherent (5-5)</button>
  </div>
  <canvas id="breathCanvas" width="320" height="250"></canvas>
  <div id="phaseTitle" class="phase">Box Breathing</div>
  <div id="metaText" class="meta">60fps Guided Wave • Press Begin</div>
  <div class="controls">
    <button id="startBtn" class="btn-main" onclick="toggleRun()">Begin Guided Session</button>
    <button id="soundBtn" class="btn-soft" onclick="toggleChime()">🔔 Soft Chime: Off</button>
  </div>
</div>
<script>
const canvas = document.getElementById('breathCanvas');
const ctx = canvas.getContext('2d');
const MODES = {
  box: [{name:'Inhale gently', secs:4, dir:1}, {name:'Hold softly', secs:4, dir:0}, {name:'Exhale slowly', secs:4, dir:-1}, {name:'Rest still', secs:4, dir:0}],
  sleep: [{name:'Inhale through nose', secs:4, dir:1}, {name:'Hold gently', secs:7, dir:0}, {name:'Long slow exhale', secs:8, dir:-1}],
  coherent: [{name:'Steady inhale', secs:5, dir:1}, {name:'Steady exhale', secs:5, dir:-1}]
};
let mode = 'box', running = false, chimeOn = false, stepIdx = 0, phaseElapsed = 0, cycles = 0, lastTs = null, radiusScale = 0.55;
let audioCtx = null;

function playChime(freq) {
  if (!chimeOn) return;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = audioCtx.createOscillator(), gain = audioCtx.createGain();
    osc.type = 'sine'; osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    gain.gain.setValueAtTime(0.001, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.06, audioCtx.currentTime + 0.08);
    gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + 1.4);
    osc.connect(gain); gain.connect(audioCtx.destination);
    osc.start(); osc.stop(audioCtx.currentTime + 1.5);
  } catch (e) {}
}

function toggleChime() {
  chimeOn = !chimeOn;
  document.getElementById('soundBtn').innerText = chimeOn ? '🔔 Soft Chime: On' : '🔔 Soft Chime: Off';
  if (chimeOn) playChime(432);
}

function setMode(m, el) {
  mode = m; running = false; stepIdx = 0; phaseElapsed = 0; cycles = 0; radiusScale = 0.55;
  document.querySelectorAll('.pill').forEach(p => p.classList.remove('active'));
  el.classList.add('active');
  document.getElementById('startBtn').innerText = 'Begin Guided Session';
  document.getElementById('phaseTitle').innerText = el.innerText;
  document.getElementById('metaText').innerText = 'Ready when you are';
}

function toggleRun() {
  running = !running;
  document.getElementById('startBtn').innerText = running ? 'Pause Session' : 'Resume Session';
  if (running) { lastTs = null; playChime(432); }
}

function draw(ts) {
  if (!lastTs) lastTs = ts;
  const dt = Math.min(0.1, (ts - lastTs) / 1000);
  lastTs = ts;

  const seq = MODES[mode];
  const cur = seq[stepIdx % seq.length];

  if (running) {
    phaseElapsed += dt;
    const t = Math.min(1, phaseElapsed / cur.secs);
    const ease = t < 0.5 ? 2*t*t : 1 - Math.pow(-2*t + 2, 2)/2;
    if (cur.dir === 1) radiusScale = 0.52 + 0.44 * ease;
    else if (cur.dir === -1) radiusScale = 0.96 - 0.44 * ease;
    document.getElementById('phaseTitle').innerText = cur.name;
    document.getElementById('metaText').innerText = `${Math.ceil(cur.secs - phaseElapsed)}s remaining • Cycle ${cycles + 1} of 4`;

    if (phaseElapsed >= cur.secs) {
      phaseElapsed = 0; stepIdx++;
      playChime(stepIdx % 2 === 0 ? 432 : 528);
      if (stepIdx % seq.length === 0) cycles++;
      if (cycles >= 4) {
        running = false; stepIdx = 0; cycles = 0;
        document.getElementById('startBtn').innerText = 'Start Another Session';
        document.getElementById('phaseTitle').innerText = 'Session Complete ✨';
        document.getElementById('metaText').innerText = 'Notice the quiet steadiness in your breath.';
      }
    }
  } else {
    radiusScale += (0.62 + Math.sin(ts * 0.0015) * 0.04 - radiusScale) * 0.05;
  }

  ctx.clearRect(0, 0, canvas.width, canvas.height);
  const cx = canvas.width / 2, cy = canvas.height / 2, baseR = 96 * radiusScale;

  for (let i = 3; i >= 1; i--) {
    ctx.beginPath();
    ctx.arc(cx, cy, baseR + i * 16, 0, Math.PI * 2);
    ctx.fillStyle = i % 2 === 0 ? 'rgba(40, 107, 93, 0.08)' : 'rgba(206, 147, 99, 0.08)';
    ctx.fill();
  }

  const grad = ctx.createRadialGradient(cx - baseR*0.25, cy - baseR*0.25, 10, cx, cy, baseR);
  grad.addColorStop(0, '#BDD5C4');
  grad.addColorStop(0.5, '#4B907C');
  grad.addColorStop(1, '#173F37');
  ctx.beginPath();
  ctx.arc(cx, cy, baseR, 0, Math.PI * 2);
  ctx.fillStyle = grad;
  ctx.fill();

  ctx.fillStyle = '#FFFFFF';
  ctx.font = '600 18px "Fraunces", serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(running ? cur.name.split(' ')[0] : 'Breathe', cx, cy);

  requestAnimationFrame(draw);
}
requestAnimationFrame(draw);
</script>
</body>
</html>
"""
