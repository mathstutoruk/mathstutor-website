// Revolving photo drum: each .personal-gallery becomes a 3D ring of photos.
// Flick or drag to spin it; it coasts, slows and settles on the nearest photo.
// Arrows, dots, keyboard, tap-a-photo and a gentle auto-turn also work.
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const icon = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
  const wrap180 = a => ((a % 360) + 540) % 360 - 180;

  document.querySelectorAll('.page .personal-gallery').forEach((list, gi) => {
    const slides = [...list.querySelectorAll('figure')];
    const n = slides.length;
    if (n < 3) return;

    const ring = document.createElement('div');
    ring.className = 'ring' + (list.classList.contains('heritage-gallery') ? ' wide' : '');
    ring.setAttribute('role', 'region');
    ring.setAttribute('aria-roledescription', 'carousel');
    ring.setAttribute('aria-label', gi === 0 ? 'Historic places photos' : 'Travel photos');
    const stage = document.createElement('div');
    stage.className = 'ring-stage';
    stage.tabIndex = 0;
    list.before(ring);
    stage.append(list);
    ring.append(stage);
    slides.forEach(s => { const im = s.querySelector('img'); if (im) { im.removeAttribute('loading'); im.draggable = false; } });

    const prev = document.createElement('button');
    const next = document.createElement('button');
    prev.className = 'gc-btn gc-prev'; prev.type = 'button'; prev.setAttribute('aria-label', 'Previous photo'); prev.innerHTML = icon('M15 18l-6-6 6-6');
    next.className = 'gc-btn gc-next'; next.type = 'button'; next.setAttribute('aria-label', 'Next photo'); next.innerHTML = icon('M9 18l6-6-6-6');
    const dots = document.createElement('div');
    dots.className = 'gc-dots';
    const dotBtns = slides.map((s, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Show ' + (s.querySelector('figcaption')?.textContent || 'photo ' + (i + 1)));
      b.addEventListener('click', () => goTo(i, true));
      dots.append(b);
      return b;
    });
    ring.append(prev, next, dots);

    const step = 360 / n;
    let w = 0, radii = [], degPerPx = 0;
    const measure = () => {
      w = slides[0].offsetWidth || 300;
      // Neighbouring photos cut through each other if both reach past the line where their planes
      // meet, so widen the drum around any wide pair (e.g. Athens and Venice), and only there
      const half = slides.map(s => s.offsetWidth / 2);
      const pair = half.map((h, i) => Math.max(w * 0.62, Math.min(h, half[(i + 1) % n]) + 10));   // photo i and the next
      radii = pair.map((_, i) => Math.max(...[-2, -1, 0, 1].map(k => pair[(i + k + n) % n])) / Math.tan(Math.PI / n));
      degPerPx = step / (w * 0.85);                 // drag one photo-width ≈ one photo
    };

    const first = slides.findIndex(f => f.hasAttribute('data-start'));
    let rot = (first >= 0 ? first : Math.floor((n - 1) / 2)) * step;   // start on the marked photo, else the middle one
    let vel = 0, target = null, dragging = false, running = false, last = 0, front = -1;

    const render = () => {
      const pos = (((rot / step) % n) + n) % n, lo = Math.floor(pos) % n;
      const R = radii[lo] + (radii[(lo + 1) % n] - radii[lo]) * (pos - Math.floor(pos));   // drum radius here
      slides.forEach((s, i) => {
        const a = wrap180(i * step - rot);
        const r = a * Math.PI / 180;
        const c = Math.cos(r);
        const x = Math.sin(r) * R;
        const z = (c - 1) * R;
        s.style.transform = `translateX(-50%) translate3d(${x.toFixed(1)}px,0,${z.toFixed(1)}px) rotateY(${a.toFixed(2)}deg)`;
        s.style.opacity = Math.abs(a) > 100 ? 0 : Math.max(0, Math.min(1, 0.25 + 0.75 * c)).toFixed(3);
        s.style.zIndex = String(Math.round(100 + c * 100));
        s.style.visibility = Math.abs(a) > 110 ? 'hidden' : 'visible';
      });
      const f = ((Math.round(rot / step) % n) + n) % n;
      if (f !== front) {
        front = f;
        slides.forEach((s, j) => s.classList.toggle('is-front', j === f));
        dotBtns.forEach((b, j) => b.setAttribute('aria-current', j === f));
      }
    };

    const frame = t => {
      const dt = Math.min(0.05, (t - last) / 1000 || 0.016);
      last = t;
      if (!dragging) {
        if (target !== null) {
          const k = reduce ? 1 : 1 - Math.exp(-dt * 9);
          rot += (target - rot) * k;
          if (Math.abs(target - rot) < 0.03) { rot = target; target = null; }
        } else if (Math.abs(vel) > 0) {
          rot += vel * dt;
          vel *= Math.exp(-dt * 3.2);               // friction
          if (Math.abs(vel) < step * 0.9) {           // slow enough: settle on nearest photo
            target = Math.round((rot + vel * 0.12) / step) * step;
            vel = 0;
          }
        }
      }
      render();
      if (dragging || target !== null || vel !== 0) requestAnimationFrame(frame);
      else running = false;
    };
    const kick = () => { if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); } };

    const goTo = (i, user) => {
      vel = 0;
      target = rot + wrap180(i * step - rot);
      kick();
      if (user) restartAuto();
    };
    const nudge = (d, user) => {
      vel = 0;
      const base = target !== null ? target : Math.round(rot / step) * step;
      target = base + d * step;
      kick();
      if (user) restartAuto();
    };

    // Drag / flick
    let startX = 0, lastX = 0, lastT = 0, moved = 0, pid = null, samples = [];
    stage.addEventListener('pointerdown', e => {
      if (e.button !== 0) return;
      pid = e.pointerId; dragging = true; moved = 0; vel = 0; target = null;
      startX = lastX = e.clientX; lastT = performance.now(); samples = [];
      stage.classList.add('dragging');
      paused = true;
      kick();
    });
    stage.addEventListener('pointermove', e => {
      if (!dragging || e.pointerId !== pid) return;
      const dx = e.clientX - lastX;
      if (Math.abs(e.clientX - startX) > 6 && !stage.hasPointerCapture(pid)) stage.setPointerCapture(pid);
      moved += Math.abs(dx);
      rot -= dx * degPerPx;
      const now = performance.now();
      samples.push({ t: now, d: -dx * degPerPx });
      samples = samples.filter(s => now - s.t < 100);
      lastX = e.clientX; lastT = now;
    });
    const end = e => {
      if (!dragging || e.pointerId !== pid) return;
      dragging = false; pid = null;
      stage.classList.remove('dragging');
      if (moved < 6 && e.type === 'pointerup') {
        const fig = document.elementsFromPoint(e.clientX, e.clientY).map(el => el.closest && el.closest('figure')).find(f => f && slides.includes(f));
        const i = fig ? slides.indexOf(fig) : -1;
        if (i >= 0 && i !== front) goTo(i, true);
        else target = Math.round(rot / step) * step;
      } else {
        const now = performance.now();
        const recent = samples.filter(s => now - s.t < 100);
        const span = recent.length ? Math.max(16, now - recent[0].t) : 16;
        vel = recent.reduce((a, s) => a + s.d, 0) / (span / 1000);   // deg per second
        vel = Math.max(-1400, Math.min(1400, vel));
        if (Math.abs(vel) < step * 0.9) { target = Math.round(rot / step) * step; vel = 0; }
      }
      kick();
      restartAuto();
      setTimeout(() => { paused = false; }, 3500);
    };
    stage.addEventListener('pointerup', end);
    stage.addEventListener('pointercancel', end);

    prev.addEventListener('click', () => nudge(-1, true));
    next.addEventListener('click', () => nudge(1, true));
    stage.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') { e.preventDefault(); nudge(-1, true); }
      if (e.key === 'ArrowRight') { e.preventDefault(); nudge(1, true); }
    });

    // Gentle auto-turn, paused while the visitor is interacting or it is off screen
    let timer, paused = false, visible = false;
    const restartAuto = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => { if (!paused && visible && !dragging && !document.hidden) nudge(1); }, 4500); };
    ring.addEventListener('mouseenter', () => { paused = true; });
    ring.addEventListener('mouseleave', () => { if (!dragging) paused = false; });
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: 0.4 }).observe(ring);

    measure(); render(); restartAuto();
    addEventListener('resize', () => { measure(); render(); });
    slides.forEach(s => s.querySelector('img')?.addEventListener('load', () => { measure(); render(); }, { once: true }));
  });
})();
