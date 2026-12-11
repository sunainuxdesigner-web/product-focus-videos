// Drop-in talking avatar for a render page (PIPELINE.md contract: window.render(t), window.DURATION, window.ready).
// Every pose is a talking pose made by talk_pose.py: <dir>/<pose>/closed.png (base), open.png and oh.png (mouth patches),
// talk.json (size, mouth box, eyes). The track comes from mouth_track.py: one letter per frame at 30 fps, c / o / u.
//
//   <div id="av"></div>
//   <script src="talking-avatar.js"></script>
//   <script>
//     const AV = TalkingAvatar({ el: document.getElementById('av'), dir: 'avatar/talk', poses: POSEMETA, track: TRACK,
//                                 timeline: [[0, 'point'], [2.05, 'wave'], [4.25, 'shock']], width: 444 });
//     window.render = (t) => { AV.render(t); /* …the rest of the scene… */ };
//   </script>
//
// POSEMETA: { pose: talk.json, … }, read by your build script (the page itself never fetches files).
// timeline: [start-seconds, pose] pairs; each switch slides to the nearest closed-mouth frame (±5 frames),
// so a pose change never cuts a syllable. Hold a pose for 1 s or more. Blinks: 0.1 s every 3.4 s, not in the
// first 0.3 s after a switch; a pose whose eye is already shut (a wink) lists only the open eye in talk.json.
(function () {
  function TalkingAvatar(o) {
    const W = o.width || 444, names = Object.keys(o.poses), track = o.track, fps = o.fps || 30;
    const mouthAt = (t) => track[Math.min(track.length - 1, Math.max(0, Math.floor(t * fps)))] || 'c';
    const html = names.map((p) => {
      const m = o.poses[p], K = W / m.w, top = W - m.h * K;   // bottom-aligned in a W×W box
      const bx = (x, y, w, h) => `position:absolute;left:${x * K}px;top:${top + y * K}px;width:${w * K}px;height:${h * K}px`;
      const [x, y, w, h] = m.box, eyes = m.eyes || [];
      return `<div data-pose="${p}" style="position:absolute;left:0;top:0;width:${W}px;height:${W}px;opacity:0">
        <img src="${o.dir}/${p}/closed.png" style="${bx(0, 0, m.w, m.h)}">
        <img data-m="o" src="${o.dir}/${p}/open.png" style="${bx(x, y, w, h)};opacity:0">
        <img data-m="u" src="${o.dir}/${p}/oh.png" style="${bx(x, y, w, h)};opacity:0">
        <svg data-blink viewBox="0 0 ${m.w} ${m.h}" style="${bx(0, 0, m.w, m.h)};display:none">
          <defs><filter id="lid_${p}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
          ${eyes.map(([ex, ey, ew, eh, col]) => `<ellipse cx="${ex}" cy="${ey - 1}" rx="${ew / 2 + 3}" ry="${eh / 2 + 4}" fill="${col}" filter="url(#lid_${p})"/>
            <path d="M${ex - ew / 2} ${ey + 2} Q${ex} ${ey + eh / 2 + 3} ${ex + ew / 2} ${ey + 2}" stroke="#1E1210" stroke-width="3.6" fill="none" stroke-linecap="round"/>`).join('')}
        </svg></div>`;
    }).join('');
    o.el.innerHTML = html;
    const els = {}; o.el.querySelectorAll('[data-pose]').forEach((d) => {
      els[d.dataset.pose] = { d, mo: d.querySelector('[data-m="o"]'), mu: d.querySelector('[data-m="u"]'), bl: d.querySelector('[data-blink]') }; });
    const timeline = o.timeline.map(([at, p]) => {
      if (at === 0) return [at, p];
      for (let k = 0; k <= 5; k++) for (const s of [-1, 1]) { const f = Math.round(at * fps) + s * k; if (track[f] === 'c') return [f / fps, p]; }
      return [at, p]; });
    const poseAt = (t) => { let cur = timeline[0]; timeline.forEach((x) => { if (t >= x[0]) cur = x; }); return cur; };
    return {
      mouthAt, poseAt, timeline,
      // returns { pose, since, mouth } so the page can add a squash-pop on a switch or a 1–2 px dip while the mouth is open
      render(t) {
        const [since, pose] = poseAt(t), mo = mouthAt(t);
        names.forEach((p) => { const e = els[p], on = p === pose;
          e.d.style.opacity = on ? 1 : 0; e.mo.style.opacity = on && mo === 'o' ? 1 : 0; e.mu.style.opacity = on && mo === 'u' ? 1 : 0;
          e.bl.style.display = on && ((t + 0.7) % 3.4) < 0.1 && t - since > 0.3 ? 'block' : 'none'; });
        return { pose, since, mouth: mo };
      },
    };
  }
  window.TalkingAvatar = TalkingAvatar;
})();
