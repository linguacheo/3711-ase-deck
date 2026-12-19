/* steps.js — click-to-build steps for html-ppt decks, powered by GSAP.
 *
 * Mark any element inside a .slide with:
 *   data-step="0"      shown when the slide opens (0 = on enter; 1, 2, 3 … = each → press)
 *   data-fx="fade"     fade | rise | grow-y | grow-x | draw | count | pop   (default: rise)
 *   data-to="35.6"     (count only) final number; data-from, data-dec, data-prefix, data-suffix optional
 *
 * → / Space / PgDn / Enter plays the next step; when a slide has no steps left
 * the key falls through to runtime.js and the deck moves on. ← / PgUp / Backspace
 * undoes one step; with no step left to undo it goes to the previous slide, which
 * opens fully built so ← keeps stepping back through it. In ?preview= mode (presenter window) and print, every step is shown.
 */
(function () {
  'use strict';
  if (!window.gsap) { console.warn('steps.js: GSAP not loaded'); return; }
  var preview = /[?&]preview=/.test(location.search);
  var NEXT = { ArrowRight: 1, ' ': 1, PageDown: 1, Enter: 1 };
  var BACK = { ArrowLeft: 1, PageUp: 1, Backspace: 1 };
  var goingBack = false;   /* true while a back key is moving the deck to the previous slide */

  function stepsOf(slide) {
    var map = {};
    slide.querySelectorAll('[data-step]').forEach(function (el) {
      var n = +el.getAttribute('data-step') || 0;
      (map[n] = map[n] || []).push(el);
    });
    return map;
  }
  function maxStep(slide) {
    var m = 0; Object.keys(stepsOf(slide)).forEach(function (k) { m = Math.max(m, +k); });
    return m;
  }
  /* length of a line/path; a slide that is not displayed yet can report 0, so <line> is measured from its attributes */
  function pathLen(el) {
    var L = 0;
    if (el.tagName.toLowerCase() === 'line') {
      L = Math.hypot(+el.getAttribute('x2') - +el.getAttribute('x1'), +el.getAttribute('y2') - +el.getAttribute('y1'));
    } else { try { L = el.getTotalLength(); } catch (e) { L = 0; } }
    return L > 0 ? Math.ceil(L) + 2 : 4000;
  }
  /* dashed lines keep their dashes: they are revealed by growing from the left instead of by dash offset */
  function isDashed(el) {
    if (el.hasAttribute('data-dashed')) return el.getAttribute('data-dashed') === '1';
    var d = getComputedStyle(el).strokeDasharray;
    var dashed = !!d && d !== 'none';
    el.setAttribute('data-dashed', dashed ? '1' : '0');
    return dashed;
  }
  function fmt(v, el) {
    var d = +(el.getAttribute('data-dec') || 0);
    return (el.getAttribute('data-prefix') || '') + v.toFixed(d) + (el.getAttribute('data-suffix') || '');
  }

  /* a line's arrowhead (marker-end) ignores stroke-dashoffset, so it is detached while the line is hidden
     and re-attached when the line has finished drawing */
  function detachMarker(el) {
    var m = el.getAttribute('marker-end');
    if (m) { el.setAttribute('data-marker-end', m); el.removeAttribute('marker-end'); }
  }
  function attachMarker(el) {
    var m = el.getAttribute('data-marker-end');
    if (m) el.setAttribute('marker-end', m);
  }

  /* a straight <line> with an arrowhead grows by moving its end point, so the head travels with the tip */
  function isArrowLine(el) {
    return el.tagName.toLowerCase() === 'line' && (el.hasAttribute('marker-end') || el.hasAttribute('data-marker-end'));
  }
  function arrowEnd(el) {
    if (!el.hasAttribute('data-x2')) { el.setAttribute('data-x2', el.getAttribute('x2')); el.setAttribute('data-y2', el.getAttribute('y2')); }
    return { x2: +el.getAttribute('data-x2'), y2: +el.getAttribute('data-y2') };
  }

  /* where a dashed line starts growing from; a path has no x1/y1, so use the left end of its box */
  function startOf(el) {
    if (el.hasAttribute('x1')) return el.getAttribute('x1') + ' ' + el.getAttribute('y1');
    try { var b = el.getBBox(); return b.x + ' ' + (b.y + b.height / 2); } catch (e) { return '0 0'; }
  }

  /* hidden starting state */
  function hide(el) {
    var fx = el.getAttribute('data-fx') || 'rise';
    gsap.killTweensOf(el);
    if (fx === 'draw' && isArrowLine(el)) {
      arrowEnd(el); attachMarker(el);
      gsap.set(el, { opacity: 0, attr: { x2: el.getAttribute('x1'), y2: el.getAttribute('y1') } });
    }
    else if (fx === 'draw') {
      detachMarker(el);
      if (isDashed(el)) gsap.set(el, { scaleX: 0, opacity: 1,
        svgOrigin: startOf(el) });
      else { var L = pathLen(el); gsap.set(el, { strokeDasharray: L, strokeDashoffset: L, opacity: 1 }); }
    }
    else if (fx === 'grow-y') gsap.set(el, { scaleY: 0, transformOrigin: '50% 100%', opacity: 1 });
    else if (fx === 'grow-x') gsap.set(el, { scaleX: 0, transformOrigin: el.getAttribute('data-from-right') ? '100% 50%' : '0% 50%', opacity: 1 });
    else if (fx === 'count') { el.textContent = fmt(+(el.getAttribute('data-from') || 0), el); gsap.set(el, { opacity: 0 }); }
    else if (fx === 'pop') gsap.set(el, { scale: .6, opacity: 0, transformOrigin: '50% 50%' });
    else if (fx === 'fade') gsap.set(el, { opacity: 0 });
    else gsap.set(el, { opacity: 0, y: 18 });
  }
  /* final state, no animation */
  function show(el) {
    var fx = el.getAttribute('data-fx') || 'rise';
    gsap.killTweensOf(el);
    gsap.set(el, { opacity: 1, y: 0, scale: 1, scaleX: 1, scaleY: 1, strokeDashoffset: 0 });
    attachMarker(el);
    if (fx === 'draw' && isArrowLine(el)) gsap.set(el, { attr: arrowEnd(el) });
    if (fx === 'count') el.textContent = fmt(+el.getAttribute('data-to'), el);
  }
  /* tweens of the step now playing; pressing → again jumps them to their end state before the next step */
  var running = [];
  function track(t) { running.push(t); return t; }
  function finishRunning() {
    var r = running; running = [];
    r.forEach(function (t) { t.progress(1); });
  }
  function play(els) {
    els.forEach(function (el, i) {
      var fx = el.getAttribute('data-fx') || 'rise';
      var delay = +(el.getAttribute('data-delay') || 0) + (el.hasAttribute('data-delay') ? 0 : i * 0.08);
      var base = { delay: delay, ease: 'power3.out' };
      if (fx === 'draw' && isArrowLine(el)) {
        track(gsap.set(el, { opacity: 1, delay: delay }));
        track(gsap.to(el, { attr: arrowEnd(el), duration: .8, ease: 'power2.out', delay: delay }));
      }
      else if (fx === 'draw') track(gsap.to(el, Object.assign(isDashed(el) ? { scaleX: 1 } : { strokeDashoffset: 0 },
        { duration: +(el.getAttribute('data-dur') || .8), ease: 'power2.inOut', delay: delay, onComplete: function () { attachMarker(el); } })));
      else if (fx === 'grow-y') track(gsap.to(el, Object.assign({ scaleY: 1, duration: +(el.getAttribute('data-dur') || .8) }, base)));
      else if (fx === 'grow-x') track(gsap.to(el, Object.assign({ scaleX: 1, duration: +(el.getAttribute('data-dur') || .8) }, base)));
      else if (fx === 'pop') track(gsap.to(el, Object.assign({ scale: 1, opacity: 1, duration: +(el.getAttribute('data-dur') || .5), ease: 'back.out(2)' }, { delay: delay })));
      else if (fx === 'count') {
        var o = { v: +(el.getAttribute('data-from') || 0) };
        gsap.set(el, { opacity: 1 });
        track(gsap.to(o, { v: +el.getAttribute('data-to'), duration: 1.2, delay: delay, ease: 'power2.out',
          onUpdate: function () { el.textContent = fmt(o.v, el); } }));
      }
      else if (fx === 'fade') track(gsap.to(el, Object.assign({ opacity: 1, duration: +(el.getAttribute('data-dur') || .6) }, base)));
      else track(gsap.to(el, Object.assign({ opacity: 1, y: 0, duration: +(el.getAttribute('data-dur') || .6) }, base)));
    });
  }

  function enter(slide) {
    running = [];
    var map = stepsOf(slide);
    slide._step = 0;
    Object.keys(map).forEach(function (k) {
      map[k].forEach(function (el) { preview || goingBack ? show(el) : hide(el); });
    });
    if (preview || goingBack) { slide._step = maxStep(slide); return; }
    if (map[0]) play(map[0]);
  }
  function advance(slide) {
    if (slide._step == null) enter(slide);
    finishRunning();   /* a step still animating snaps to its end, so → never waits */
    if (slide._step >= maxStep(slide)) return false;
    slide._step += 1;
    var els = stepsOf(slide)[slide._step];
    if (els) play(els);
    return true;
  }

  /* undo the last step; false when there is nothing to undo (a step with no elements is skipped) */
  function retreat(slide) {
    if (slide._step == null) return false;
    finishRunning();
    if (slide._step <= 0) return false;
    var els = stepsOf(slide)[slide._step] || [];
    slide._step -= 1;
    els.forEach(function (el) {
      track(gsap.to(el, { opacity: 0, duration: .2, ease: 'power1.out', onComplete: function () { hide(el); } }));
    });
    return els.length ? true : retreat(slide);
  }

  function init() {
    if (preview) {  /* presenter thumbnails / exports: no slide fade, everything in final state */
      var st = document.createElement('style');
      st.textContent = '.slide,.slide *{transition:none!important}';
      document.head.appendChild(st);
    }
    var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
    slides.forEach(function (s) {
      new MutationObserver(function () {
        var on = s.classList.contains('is-active');
        if (on && !s._on) enter(s);
        s._on = on;
      }).observe(s, { attributes: true, attributeFilter: ['class'] });
      if (s.classList.contains('is-active')) { s._on = true; enter(s); }
    });
    /* capture phase: runs before runtime.js so a build step can swallow the key */
    window.addEventListener('keydown', function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      var cur = document.querySelector('.slide.is-active');
      if (BACK[e.key]) {
        if (cur && retreat(cur)) { e.preventDefault(); e.stopImmediatePropagation(); return; }
        goingBack = true;   /* runtime.js now changes slide; cleared after the slide observers have run */
        setTimeout(function () { goingBack = false; }, 0);
        return;
      }
      if (!NEXT[e.key]) return;
      if (cur && advance(cur)) { e.preventDefault(); e.stopImmediatePropagation(); }
    }, true);
    window.addEventListener('beforeprint', function () {
      document.querySelectorAll('[data-step]').forEach(show);
    });
  }
  if (document.readyState !== 'loading') init(); else document.addEventListener('DOMContentLoaded', init);
})();
