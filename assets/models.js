/* Pure model functions shared by the interactive plots and numerical checks. */
(function (scope) {
  'use strict';
  const KB = 8.617333262145e-5; // eV / K
  const model = {
    KB,
    band: (k, t, offset = 0) => offset - 2 * t * Math.cos(k),
    phonon: (k, K, M) => 2 * Math.sqrt(K / M) * Math.abs(Math.sin(k / 2)),
    fermi: (energy, temperature) => temperature === 0 ? (energy < 0 ? 1 : energy > 0 ? 0 : 0.5) : 1 / (Math.exp(energy / (KB * temperature)) + 1),
    landau: (m, a, h) => a * m * m / 2 + m ** 4 / 4 - h * m,
    ssh: (k, t1, t2) => Math.sqrt(Math.max(0, t1 * t1 + t2 * t2 + 2 * t1 * t2 * Math.cos(k))),
    winding: (t1, t2) => Math.abs(t1-t2) < 1e-9 ? null : (t2 > t1 ? 1 : 0),
    diffraction: (q, N) => {
      let re=0, im=0;
      for (let j=0; j<N; j++) { re+=Math.cos(q*j); im+=Math.sin(q*j); }
      return (re*re+im*im)/(N*N);
    },
    samples: (fn, lo, hi, count=401) => Array.from({length:count}, (_,i) => {const x=lo+(hi-lo)*i/(count-1); return [x,fn(x)];}),
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = model;
  else scope.PhysicsModels = model;
})(typeof window !== 'undefined' ? window : globalThis);
