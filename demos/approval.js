/* "Draft, then decide": the case-review approval card with made-up cases.
   The sample system never changes until the reader approves. Three of the four cases show a check
   that stops a bad write: the scope check, the recheck before write, and a saved test.
   Each case ends one way: written on a yes, held for a fresh draft, or overruled. Nothing here touches a real system. */
(function () {
  function ping(name) {
    try { if (!ping[name] && window.goatcounter && window.goatcounter.count) { ping[name] = 1; window.goatcounter.count({ path: name, title: name, event: true }); } } catch (e) {}
  }

  const CASES = [
    { title: 'Thermostat shows offline after a Wi-Fi change',
      ctx: 'Waiting on engineering for 6 days. The linked ticket says the fix shipped yesterday.',
      kind: 'Email to the resident',
      text: 'The fix for your offline thermostat shipped yesterday. Please restart the hub, and reply here if it still shows offline.',
      status: 'Waiting on engineering', after: 'Waiting on resident' },
    { title: 'Lock battery alerts that won\'t clear',
      ctx: 'Nine residents at the same sample property reported the same alert this week.',
      kind: 'Email to one resident',
      text: 'Please replace the batteries in your lock and the alert should clear.',
      status: 'Escalated', after: 'Escalated', redirected: 'Escalated, property notified',
      check: 'scope', blocks: ['approve', 'edit'],
      stop: 'The scope check stopped it. Nine residents at this property have the same alert, so a message to one resident is the wrong move. Try Redirect.' },
    { title: 'Resident app keeps logging out',
      ctx: 'Waiting on the resident for 3 days with no reply.',
      kind: 'Note to Tier 1',
      text: 'No reply in 3 days. Close the case as resolved.',
      status: 'Pending', after: 'Closed',
      check: 'recheck', blocks: ['approve', 'edit', 'redirect'],
      stop: 'The recheck before write stopped it. The resident replied 4 minutes ago, after this draft was written. Nothing changed, and the case goes back for a fresh draft.' },
    { title: 'Leak sensor stopped reporting',
      ctx: 'Escalated to engineering this morning.',
      kind: 'Note to Tier 1',
      text: 'Engineering is on it under ticket {TICKET}. Tell the resident we\'ll update them by Friday.',
      status: 'Escalated', after: 'Waiting on engineering',
      check: 'test', blocks: ['approve', 'redirect'],
      stop: 'A saved test stopped it. The draft still has a placeholder where the ticket number belongs. That mistake was caught once before and turned into a test. Try Edit.' },
  ];

  function approvalDemo(root) {
    let i, out, caught, tests, log, done;
    const $ = (s) => root.querySelector(s);
    const esc = (s) => s.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
    const stamp = () => { const d = new Date(2026, 0, 12, 9, 2 + log.length * 3); return d.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }); };

    function start(focus) { i = 0; out = { written: 0, held: 0, overruled: 0 }; caught = 0; tests = 0; log = []; show(focus); }
    function show(focus) {
      const c = CASES[i]; done = false;
      $('[data-a="card"]').innerHTML = `
        <div class="cid">Sample case ${i + 1} of ${CASES.length}</div>
        <div class="ttl">${esc(c.title)}</div><p class="ctx">${esc(c.ctx)}</p>
        <div class="drafted"><div class="kind">Drafted next step: ${esc(c.kind)}</div><p data-a="text">${esc(c.text)}</p></div>
        <div class="acts" data-a="acts">
          <button class="primary" data-do="approve" type="button">Approve</button>
          <button data-do="edit" type="button">Edit</button>
          <button data-do="redirect" type="button">Redirect</button>
          <button data-do="overrule" type="button">Overrule</button></div>
        <div data-a="extra"></div><div data-a="result" aria-live="polite"></div>`;
      root.querySelectorAll('[data-do]').forEach((b) => b.onclick = () => act(b.dataset.do));
      sys(c.status, false);
      if (focus) { const t = $('[data-a="card"] .ttl'); t.tabIndex = -1; t.focus(); }   // keyboard users land on the new case
    }
    function sys(status, changed) {
      $('[data-a="status"]').textContent = status;
      $('[data-a="state"]').innerHTML = changed ? '<span class="pill changed">Changed on your yes</span>' : '<span class="pill same">Unchanged</span>';
      $('[data-a="writes"]').textContent = out.written;
      $('[data-a="log"]').innerHTML = log.length ? log.map((l) => `<li>${esc(l)}</li>`).join('') : '<li>No writes yet.</li>';
    }
    function say(ok, msg) { $('[data-a="result"]').innerHTML = `<div class="result ${ok ? 'good' : 'bad'}">${esc(msg)}</div>`; }
    function finish(how, ok, msg, status) {
      done = true; out[how]++;
      root.querySelectorAll('[data-a="acts"] button').forEach((b) => b.disabled = true);
      $('[data-a="extra"]').innerHTML = '';
      say(ok, msg);
      $('[data-a="result"]').insertAdjacentHTML('beforeend',
        `<p class="d-next"><button class="primary" data-a="next" type="button">${i < CASES.length - 1 ? 'Next case' : 'See the summary'}</button></p>`);
      sys(status || CASES[i].status, how === 'written');
      $('[data-a="next"]').onclick = () => { if (i < CASES.length - 1) { i++; show(true); } else summary(); };
      $('[data-a="next"]').focus();
    }
    function stopped(c) {            // a check caught a bad write before it ran
      caught++;
      if (c.check === 'recheck') return finish('held', false, c.stop);
      $('[data-a="extra"]').innerHTML = '';
      say(false, c.stop);
    }
    function write(what) { log.unshift(`${stamp()} · ${what} · logged`); }
    function act(kind) {
      if (done) return;
      const c = CASES[i];
      ping('demo-approval-first-decision');
      $('[data-a="extra"]').innerHTML = ''; $('[data-a="result"]').innerHTML = '';
      if (kind === 'overrule') {
        tests++;
        return finish('overruled', true, 'Nothing written. Your reason is saved as a test, so the next version of the workflow gets this case right.');
      }
      if (c.blocks && c.blocks.includes(kind)) return stopped(c);
      if (kind === 'approve') { write(`${c.kind} sent`); return finish('written', true, 'Written on your yes, and logged.', c.after); }
      if (kind === 'edit') {
        $('[data-a="extra"]').innerHTML = `<label class="d-label" for="d-ta">Your version</label>
          <textarea id="d-ta" rows="3" data-a="ta">${esc(c.text.replace('{TICKET}', 'ENG-1042'))}</textarea>
          <p class="d-next"><button class="primary" data-a="save" type="button">Save and approve</button></p>`;
        $('[data-a="ta"]').focus();
        $('[data-a="save"]').onclick = () => {
          const txt = $('[data-a="ta"]').value;
          if (/\{TICKET\}/.test(txt)) { caught++; say(false, 'The saved test stopped it again: the placeholder is still there.'); return; }
          $('[data-a="text"]').textContent = txt; tests++; write(`${c.kind} sent (your edit)`);
          finish('written', true, 'Your edit went out and was logged. The difference between the draft and your edit is saved as a test.', c.after);
        };
        return;
      }
      if (kind === 'redirect') {
        $('[data-a="extra"]').innerHTML = `<label class="d-label" for="d-to">Send it somewhere else</label>
          <select id="d-to" data-a="to"><option>Note to property staff and a Jira ticket</option><option>Note to Tier 1</option><option>Reply in the Slack thread</option></select>
          <p class="d-next"><button class="primary" data-a="send" type="button">Redirect and approve</button></p>`;
        $('[data-a="to"]').focus();
        $('[data-a="send"]').onclick = () => {
          const to = $('[data-a="to"]').value; write(to);
          finish('written', true, `Redirected: ${to}. Written on your yes, and logged.`, c.redirected || c.after);
        };
      }
    }
    function summary() {
      const corr = tests === 1 ? 'Your one correction became a test for the next version.'
        : tests ? `Your ${tests} corrections became tests for the next version.` : 'Corrections you make become tests for the next version.';
      $('[data-a="card"]').innerHTML = `<div class="cid">Summary of ${CASES.length} cases</div>
        <div class="ttl">${out.written} written on your yes, ${out.held} held for a fresh draft, ${out.overruled} overruled</div>
        <p class="ctx">Checks stopped ${caught} bad ${caught === 1 ? 'write' : 'writes'} before ${caught === 1 ? 'it' : 'they'} ran. ${corr}</p>
        <button class="primary" data-a="again" type="button">Start over</button>`;
      $('[data-a="again"]').onclick = () => start(true);
      $('[data-a="again"]').focus();
    }
    root.innerHTML = `
    <h3>Draft, then decide</h3>
    <p class="d-lede">Four made-up stuck cases, each with a drafted next step. You're the approver. The sample system doesn't change until you say yes.</p>
    <div class="ap"><div class="card" data-a="card"></div>
      <div class="card sys"><h4>Sample system</h4>
        <dl><dt>Case status</dt><dd data-a="status"></dd><dt>Since the draft</dt><dd data-a="state"></dd><dt>Writes so far</dt><dd data-a="writes">0</dd></dl>
        <ul class="log" data-a="log"></ul></div></div>
    <p class="d-takeaway">The workflow proposes, and nothing changes until a person approves the exact text.</p>
    <p class="d-note">Made-up cases and a pretend system. Nothing here touches Salesforce, Jira, or Slack.</p>`;
    start();
  }

  document.querySelectorAll('[data-demo="approval"]').forEach((el) => {
    approvalDemo(el);
    const sec = el.closest('[data-try]'); if (sec) sec.hidden = false;
  });
})();
