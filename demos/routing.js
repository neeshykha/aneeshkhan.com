/* "Who gets the next case?" A shared queue that agents check when they can, next to push routing.
   Same made-up arrivals feed both lanes. One tick is one simulated minute. Click to start, pausable,
   no autoplay (WCAG 2.2.2). Illustrative numbers only, never team data. */
(function () {
  function ping(name) {   // one GoatCounter event per page view, when the counter is on
    try { if (!ping[name] && window.goatcounter && window.goatcounter.count) { ping[name] = 1; window.goatcounter.count({ path: name, title: name, event: true }); } } catch (e) {}
  }

  function routingDemo(root) {
    const AGENTS = 4, CAP = 2, TICK_MS = 110;
    const $ = (s) => root.querySelector(s);
    let rate, checkEvery, t, timer = null, offline = false, rng, rngJ, lanes, seed = 7;

    function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let x = Math.imul(a ^ a >>> 15, 1 | a);
      x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }

    function newLane(kind) {
      return { kind, queue: [], waits: [], handedBack: 0,
        agents: Array.from({ length: AGENTS }, () => ({ slots: [], next: Math.floor(rngJ() * checkEvery), online: true })) };
    }
    function reset() {
      rate = +$('[data-r="rate"]').value; checkEvery = +$('[data-r="check"]').value;
      rng = mulberry32(seed); rngJ = mulberry32(seed + 99); t = 0; offline = false;
      lanes = [newLane('pull'), newLane('push')];
      $('[data-r="off"]').textContent = 'Sign Agent 1 off';
      render();
    }
    function assign(lane, agent) { const c = lane.queue.shift(); lane.waits.push(t - c.born); agent.slots.push(c); }
    function tick() {
      t++;
      if (rng() < rate / 60) {                       // the same arrival hits both lanes
        const work = 15 + Math.floor(rng() * 20);
        for (const L of lanes) L.queue.push({ born: t, left: work });
      }
      for (const L of lanes) {
        for (const a of L.agents) {
          if (!a.online) continue;                     // a signed-off agent works nothing
          for (const s of a.slots) s.left--;
          a.slots = a.slots.filter((s) => s.left > 0);
        }
        if (L.kind === 'pull') {
          for (const a of L.agents) {
            if (!a.online || t < a.next) continue;
            while (a.slots.length < CAP && L.queue.length) assign(L, a);
            a.next = t + Math.max(1, Math.round(checkEvery * (0.6 + 0.8 * rngJ())));
          }
        } else {
          while (L.queue.length) {
            const free = L.agents.filter((a) => a.online && a.slots.length < CAP);
            if (!free.length) break;
            free.sort((x, y) => x.slots.length - y.slots.length);   // most open capacity first
            assign(L, free[0]);
          }
        }
      }
      render();
    }
    function toggleOff() {
      offline = !offline;
      for (const L of lanes) {
        const a = L.agents[0];
        a.online = !offline;
        if (offline && L.kind === 'push') {          // handback flow: open cases return to the routed queue
          L.handedBack += a.slots.length;
          L.queue.unshift(...a.slots.map((s) => ({ born: s.born, left: s.left })));
          a.slots = [];
        }
        if (!offline) a.next = t;
      }
      $('[data-r="off"]').textContent = offline ? 'Sign Agent 1 back on' : 'Sign Agent 1 off';
      render();
    }
    const avg = (xs) => xs.length ? Math.round(xs.slice(-40).reduce((p, c) => p + c, 0) / Math.min(xs.length, 40)) : 0;
    function render() {
      for (const L of lanes) {
        const el = root.querySelector(`[data-lane="${L.kind}"]`);
        const oldest = L.queue.length ? t - L.queue[0].born : 0;
        const shown = L.queue.slice(0, 18).map((c) => `<i class="dot${t - c.born >= 20 ? ' old' : ''}"></i>`).join('');
        el.querySelector('.q').innerHTML = `<span class="lbl">Waiting, no owner</span>${shown}${L.queue.length > 18 ? `<span class="qmore">+${L.queue.length - 18}</span>` : ''}`;
        el.querySelector('.agents').innerHTML = L.agents.map((a, i) =>
          `<div class="agent${a.online ? '' : ' off'}">Agent ${i + 1}${a.online ? '' : ' (off)'}<div class="slots">${
            Array.from({ length: CAP }, (_, k) => `<i class="slot${k < a.slots.length ? ' busy' : ''}"></i>`).join('')}</div></div>`).join('');
        const stuck = L.agents.filter((a) => !a.online).reduce((p, a) => p + a.slots.length, 0);
        el.querySelector('[data-s="avg"]').textContent = `${avg(L.waits)} min`;
        el.querySelector('[data-s="oldest"]').textContent = `${oldest} min`;
        el.querySelector('[data-s="stuck"]').textContent = L.kind === 'pull' ? `${stuck}` : `${L.handedBack}`;
      }
      const h = Math.floor(t / 60), m = t % 60;
      $('[data-r="clock"]').textContent = `Simulated time ${h}h ${String(m).padStart(2, '0')}m`;
    }
    function play() {
      if (timer) { clearInterval(timer); timer = null; $('[data-r="play"]').textContent = 'Play'; return; }
      ping('demo-routing-play');
      timer = setInterval(tick, TICK_MS); $('[data-r="play"]').textContent = 'Pause';
    }
    root.innerHTML = `
    <h3>Who gets the next case?</h3>
    <p class="d-lede">Both lanes get the same new cases. In the shared queue, agents check for work when they get a chance. With push routing, each case goes to whoever has the most room.</p>
    <div class="d-controls">
      <button class="primary" data-r="play" type="button">Play</button>
      <button data-r="off" type="button">Sign Agent 1 off</button>
      <button data-r="reset" type="button">Reset</button>
      <label><span>New cases per hour: <b data-v="rate">12</b></span><input data-r="rate" type="range" min="4" max="20" value="12"></label>
      <label><span>Agents check the queue every <b data-v="check">30</b> min</span><input data-r="check" type="range" min="5" max="60" step="5" value="30"></label>
      <span class="clock" data-r="clock"></span>
    </div>
    <div class="lanes">
      ${['pull', 'push'].map((k) => `<div class="lane ${k}" data-lane="${k}">
        <h4>${k === 'pull' ? 'Before: a shared queue' : 'After: push routing'}</h4>
        <p class="how">${k === 'pull' ? 'A case waits until someone with room checks the queue.' : 'A case goes to the freest agent the moment it lands.'}</p>
        <div class="q"></div><div class="agents"></div>
        <div class="stats"><div class="stat"><b data-s="avg">0 min</b><span>average wait for an owner</span></div>
        <div class="stat"><b data-s="oldest">0 min</b><span>oldest case with no owner</span></div>
        <div class="stat"><b data-s="stuck">0</b><span>${k === 'pull' ? 'open cases stuck with a signed-off agent' : 'cases handed back to the queue at sign-off'}</span></div></div>
      </div>`).join('')}
    </div>
    <p class="d-takeaway">Agents work at the same speed in both lanes. Push routing removes the time a case sits with no owner.</p>
    <p class="d-note">An illustrative model with made-up arrivals and handle times, not team data. Red dots have waited 20 minutes or more.</p>`;
    $('[data-r="play"]').onclick = play;
    $('[data-r="off"]').onclick = toggleOff;
    $('[data-r="reset"]').onclick = () => { if (timer) play(); seed++; reset(); };
    for (const k of ['rate', 'check']) $(`[data-r="${k}"]`).oninput = (ev) => {
      $(`[data-v="${k}"]`).textContent = ev.target.value;
      if (k === 'rate') rate = +ev.target.value; else checkEvery = +ev.target.value;
    };
    reset();
  }

  document.querySelectorAll('[data-demo="routing"]').forEach((el) => {
    routingDemo(el);
    const sec = el.closest('[data-try]'); if (sec) sec.hidden = false;
  });
})();
