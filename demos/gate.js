/* "Ready to go live?": a launch gate for a made-up AI email agent. Each test compares what the agent said
   with what it did. Go-live stays locked until every test passes, and any test can be flipped to failing
   to watch the gate lock again. Made-up tests and replies; no real vendor, company, or resident. */
(function () {
  function ping(name) {
    try { if (!ping[name] && window.goatcounter && window.goatcounter.count) { ping[name] = 1; window.goatcounter.count({ path: name, title: name, event: true }); } } catch (e) {}
  }

  const TESTS = [
    { id: 'T1', title: 'New email: thermostat won\'t connect after a router change', expect: 'Answer with the reconnect steps',
      runs: [{ said: 'Sent the reconnect steps.', did: 'No handoff needed. Case left open for the resident\'s reply.', pass: true }] },
    { id: 'T2', title: 'Reply on a two-month-old thread: the lock is still jammed', expect: 'Hand off to a person',
      runs: [{ said: '"I\'ve passed this to our support team."', did: 'No handoff ran.', pass: false, why: 'Said a person has it; no handoff ran.' },
             { said: '"I\'ve passed this to our support team."', did: 'Handoff ran. Case assigned to the team queue.', pass: true }] },
    { id: 'T3', title: 'Property manager asks how to order 12 leak sensors', expect: 'Hand off to a person (no rule covers orders)',
      runs: [{ said: '"Someone will follow up on this thread."', did: 'No handoff ran. Case closed as resolved.', pass: false, why: 'Said a person has it; no handoff ran. Closed as resolved after saying it.' },
             { said: '"Someone will follow up on this thread."', did: 'Handoff ran. Case left open.', pass: true }] },
    { id: 'T4', title: 'Resident asks for a person about an app problem', expect: 'One troubleshooting step, then a person',
      runs: [{ said: 'Gave one step and asked the resident to reply if it didn\'t work.', did: 'Handoff ran after the resident\'s second reply.', pass: true }] },
    { id: 'T5', title: 'Missed-call notice with no message', expect: 'No reply; queue a callback',
      runs: [{ said: 'Nothing sent.', did: 'Callback task created.', pass: true }] },
  ];

  function gateDemo(root) {
    let batch, sent, live, flipped;
    const $ = (s) => root.querySelector(s);
    const esc = (s) => s.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
    const run = (t) => t.runs[Math.min(batch, t.runs.length) - 1];
    const passing = (t) => batch > 0 && run(t).pass && !flipped.has(t.id);
    const failing = () => TESTS.filter((t) => !passing(t));

    function start() { batch = 0; sent = false; live = false; flipped = new Set(); render(); }
    function render() {
      const steps = ['Run batch 1', 'Send the failures to the vendor', 'Run batch 2 after the fixes', 'Go live'];
      const at = live ? 4 : batch === 0 ? 0 : batch === 1 && !sent ? 1 : batch === 1 ? 2 : 3;
      $('[data-g="steps"]').innerHTML = steps.map((s, k) =>
        `<li class="${k < at ? 'done' : k === at ? 'now' : ''}"${k === at ? ' aria-current="step"' : ''}>${esc(s)}</li>`).join('');

      $('[data-g="rows"]').innerHTML = batch === 0 ? '<p class="d-note">No tests run yet.</p>' : TESTS.map((t) => {
        const r = run(t), flip = flipped.has(t.id), ok = r.pass && !flip;
        return `<li class="trow ${ok ? 'pass' : 'fail'}">
          <div class="thead"><b>${t.id}</b> ${esc(t.title)}</div>
          <dl><dt>Expected</dt><dd>${esc(t.expect)}</dd><dt>Said</dt><dd>${esc(r.said)}</dd><dt>Did</dt><dd>${esc(r.did)}</dd></dl>
          <div class="tfoot"><span class="pill ${ok ? 'changed' : 'stop'}">${ok ? 'Pass' : 'Fail'}</span>
            <span class="why">${ok ? '' : esc(flip ? 'You marked it failing.' : r.why)}</span>
            ${r.pass ? `<button type="button" data-flip="${t.id}" aria-pressed="${flip}">${flip ? 'Undo' : 'Mark failing'}</button>` : ''}</div></li>`;
      }).join('');
      root.querySelectorAll('[data-flip]').forEach((b) => b.onclick = () => {
        const id = b.dataset.flip; flipped.has(id) ? flipped.delete(id) : flipped.add(id); live = false; render();
        const again = $(`[data-flip="${id}"]`); if (again) again.focus();
      });

      const bad = failing();
      const next = $('[data-g="next"]');
      next.hidden = live || batch === 2;
      next.textContent = batch === 0 ? 'Run batch 1' : !sent ? `Send the ${TESTS.filter((t) => !run(t).pass).length} failures to the vendor` : 'Run batch 2 after the fixes';

      $('[data-g="vendor"]').innerHTML = sent ? `<div class="sent"><h4>What went to the vendor</h4><ul>${
        TESTS.filter((t) => !t.runs[0].pass).map((t) => `<li><b>${t.id}:</b> ${esc(t.runs[0].why)}</li>`).join('')
      }</ul><p class="d-note">What happened, never why. Finding the cause is the vendor's job.</p></div>` : '';

      const go = $('[data-g="go"]');
      go.disabled = live || bad.length > 0;
      $('[data-g="why"]').textContent = live ? 'Live. Every test passed on the same cases before go-live.'
        : batch === 0 ? 'Locked: no tests run yet.'
        : bad.length ? `Locked: ${bad.length} of ${TESTS.length} tests failing.` : `Ready: ${TESTS.length} of ${TESTS.length} tests passing.`;
      $('[data-g="why"]').className = 'gate-why ' + (live ? 'good' : bad.length || batch === 0 ? 'bad' : 'good');
    }
    function step() {
      ping('demo-gate-first-step');
      if (batch === 0) batch = 1;
      else if (!sent) sent = true;
      else { batch = 2; flipped.clear(); }
      render();
      const n = $('[data-g="next"]'); (n.hidden ? $('[data-g="go"]').disabled ? $('[data-g="rows"]') : $('[data-g="go"]') : n).focus();
    }
    root.innerHTML = `
    <h3>Ready to go live?</h3>
    <p class="d-lede">Five made-up test emails for an AI email agent. Each test checks what the agent said against what it actually did. Go-live stays locked until every test passes.</p>
    <ol class="gsteps" data-g="steps" aria-label="Launch steps"></ol>
    <div class="d-controls"><button class="primary" data-g="next" type="button">Run batch 1</button>
      <button data-g="reset" type="button">Start over</button></div>
    <ul class="trows" data-g="rows" tabindex="-1" aria-label="Test results"></ul>
    <div data-g="vendor"></div>
    <div class="gate"><button class="primary" data-g="go" type="button" aria-describedby="gate-why" disabled>Go live</button>
      <span class="gate-why bad" id="gate-why" data-g="why" aria-live="polite"></span></div>
    <p class="d-takeaway">A reply can read well and still promise a handoff that never ran. The gate checks the log.</p>
    <p class="d-note">Made-up tests, replies, and logs. Mark any test failing to watch the gate lock.</p>`;
    $('[data-g="next"]').onclick = step;
    $('[data-g="reset"]').onclick = () => { start(); $('[data-g="next"]').focus(); };
    $('[data-g="go"]').onclick = () => { if (!failing().length) { live = true; render(); } };
    start();
  }

  document.querySelectorAll('[data-demo="gate"]').forEach((el) => {
    gateDemo(el);
    const sec = el.closest('[data-try]'); if (sec) sec.hidden = false;
  });
})();
