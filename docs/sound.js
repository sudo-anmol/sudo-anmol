// Everything you hear is made here: wind, and fireworks timed to the video.
export const LOOP = 10.5;
export const BURSTS = [[0, .7], [1.47, 1], [3.1, .75], [4.6, .8], [6.3, .85], [7.5, .75], [9.1, 1]];
const LAG = .22; // light arrives before sound

function noise(ctx, seconds) {
  const buf = ctx.createBuffer(1, ctx.sampleRate * seconds, ctx.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
  return buf;
}
export function createNight(ctx) {
  const out = ctx.createGain(), hiss = noise(ctx, 4);
  const room = ctx.createConvolver(), ir = ctx.createBuffer(2, ctx.sampleRate * 2.6, ctx.sampleRate);
  for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length) ** 3.5; }
  room.buffer = ir;
  const far = ctx.createBiquadFilter(); far.type = 'lowpass'; far.frequency.value = 1500;
  const wet = ctx.createGain(); wet.gain.value = .55;
  room.connect(far).connect(wet).connect(out);

  for (const [freq, q, level, speed, pan] of [[260, .6, .42, .09, -.4], [620, 1.4, .13, .15, .5]]) {
    const src = ctx.createBufferSource(); src.buffer = hiss; src.loop = true; src.playbackRate.value = .8 + speed;
    const f = ctx.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = freq; f.Q.value = q;
    const g = ctx.createGain(); g.gain.value = level;
    const lfo = ctx.createOscillator(), depth = ctx.createGain(), sweep = ctx.createGain();
    lfo.frequency.value = speed; depth.gain.value = level * .6; sweep.gain.value = freq * .35;
    lfo.connect(depth).connect(g.gain); lfo.connect(sweep).connect(f.frequency);
    const p = ctx.createStereoPanner(); p.pan.value = pan;
    src.connect(f).connect(g).connect(p).connect(out); src.start(); lfo.start();
  }

  function firework(when, size) {
    const t = when + LAG, p = ctx.createStereoPanner(); p.pan.value = -.55; p.connect(out); p.connect(room);
    const thump = ctx.createOscillator(), tg = ctx.createGain();
    thump.frequency.setValueAtTime(115, t); thump.frequency.exponentialRampToValueAtTime(42, t + .3);
    tg.gain.setValueAtTime(0, t); tg.gain.linearRampToValueAtTime(.4 * size, t + .008); tg.gain.exponentialRampToValueAtTime(.001, t + .55);
    thump.connect(tg).connect(p); thump.start(t); thump.stop(t + .6);
    const bang = ctx.createBufferSource(), bf = ctx.createBiquadFilter(), bg = ctx.createGain();
    bang.buffer = hiss; bf.type = 'lowpass'; bf.frequency.setValueAtTime(1900, t); bf.frequency.exponentialRampToValueAtTime(220, t + .4);
    bg.gain.setValueAtTime(0, t); bg.gain.linearRampToValueAtTime(.34 * size, t + .004); bg.gain.exponentialRampToValueAtTime(.001, t + .5);
    bang.connect(bf).connect(bg).connect(p); bang.start(t, Math.random() * 3); bang.stop(t + .55);
    for (let i = 0; i < 26 * size; i++) {
      const c = ctx.createBufferSource(), cf = ctx.createBiquadFilter(), cg = ctx.createGain(), ct = t + .22 + Math.random() ** 1.4 * 1.1;
      c.buffer = hiss; cf.type = 'bandpass'; cf.frequency.value = 1800 + Math.random() * 2600; cf.Q.value = 2;
      cg.gain.setValueAtTime(.075 * size * (1 - (ct - t) / 1.6), ct); cg.gain.exponentialRampToValueAtTime(.0005, ct + .035);
      c.connect(cf).connect(cg).connect(p); c.start(ct, Math.random() * 3); c.stop(ct + .05);
    }
  }
  return { out, firework };
}
