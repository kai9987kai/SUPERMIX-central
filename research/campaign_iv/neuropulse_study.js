// Campaign IV §3: NeuroPulse-CableLab numerical study, using ONLY the page's own isolatedCableExperiment sandbox
// (non-destructive, Float64, deterministic). Run by html_lab_bridge.py --lab expr --setup "$(cat this)".
// A. Integrator x dt convergence: euler / rush_larsen / rk4 at dt in {0.04,0.02,0.01,0.005}, 30 ms, 8 uA/cm2;
//    error = RMS of the final voltage profile vs an RK4 dt=0.00125 reference; empirical order = log2(err(h)/err(h/2)).
// B. Trajectory convergence: probe-voltage time series sampled every 0.25 ms (chunked calls carrying state through
//    the sandbox's `initial` argument), vs the reference; spike-count agreement.
// C. Conduction velocity vs axial coupling gAx in {0.25,0.5,1,2,4} x default: first 0 mV crossing time per compartment,
//    velocity = 1/slope over the middle half of the cable; cable theory predicts v ~ sqrt(gAx) (log-log slope 0.5).
(() => {
  const gAx0 = gAx, out = { N, gAx_default: gAx0, dx_um, bc, page_version: "3.0.0" };
  const ref = isolatedCableExperiment({ current: 8, measure: 30, h: 0.00125, method: "rk4" });
  const rms = (a, b) => Math.sqrt(a.reduce((s, x, i) => s + (x - b[i]) ** 2, 0) / a.length);
  out.reference = { method: "rk4", dt: 0.00125, spikes: ref.spikes };
  out.convergence = [];
  for (const method of ["euler", "rush_larsen", "rk4"]) {
    let prev = null;
    for (const h of [0.04, 0.02, 0.01, 0.005]) {
      let r; try { r = isolatedCableExperiment({ current: 8, measure: 30, h, method }); } catch (e) { out.convergence.push({ method, h, error: String(e) }); continue; }
      const err = rms(r.voltage, ref.voltage);
      out.convergence.push({ method, h, final_profile_rms_mV: err, spikes: r.spikes, finite: r.voltage.every(Number.isFinite),
                             empirical_order: prev ? Math.log2(prev / err) : null });
      prev = err;
    }
  }
  const traj = (method, h, total = 30, chunk = 0.25) => {
    let st = null; const ys = [];
    for (let t = 0; t < total - 1e-9; t += chunk) {
      const r = isolatedCableExperiment({ current: 8, measure: chunk, h, method, initial: st });
      st = r.state; ys.push(r.probeVoltage);
    }
    return ys;
  };
  const tref = traj("rk4", 0.0025);
  out.trajectory = [];
  for (const method of ["euler", "rush_larsen", "rk4"]) for (const h of [0.025, 0.01, 0.005]) {
    const y = traj(method, h);
    out.trajectory.push({ method, h, probe_trace_rms_mV: rms(y, tref), max_abs_mV: Math.max(...y.map((v, i) => Math.abs(v - tref[i]))) });
  }
  out.velocity = [];
  for (const k of [0.25, 0.5, 1, 2, 4]) {
    gAx = gAx0 * k;
    const h = Math.min(0.005, 0.4 / (2 * gAx * 2));
    let st = null; const cross = new Array(N).fill(null); let prevV = null;
    for (let t = 0; t < 40 - 1e-9; t += 0.05) {
      const r = isolatedCableExperiment({ current: 30, measure: 0.05, h, method: "rk4", initial: st });
      st = r.state;
      for (let i = 0; i < N; i++) if (cross[i] === null && prevV && prevV[i] < 0 && r.voltage[i] >= 0) cross[i] = t + 0.05;
      prevV = r.voltage;
    }
    const idx = []; for (let i = Math.floor(N / 4); i < Math.floor(3 * N / 4); i++) if (cross[i] !== null) idx.push(i);
    let slope = null;
    if (idx.length > 3) {
      const mx = idx.reduce((s, i) => s + i, 0) / idx.length, my = idx.reduce((s, i) => s + cross[i], 0) / idx.length;
      slope = idx.reduce((s, i) => s + (i - mx) * (cross[i] - my), 0) / idx.reduce((s, i) => s + (i - mx) ** 2, 0);
    }
    out.velocity.push({ gAx_multiplier: k, gAx, dt: h, compartments_crossed_mid: idx.length,
                        ms_per_compartment: slope, compartments_per_ms: slope ? Math.abs(1 / slope) : null });
  }
  gAx = gAx0;
  const v = out.velocity.filter(r => r.compartments_per_ms);
  if (v.length > 2) {
    const xs = v.map(r => Math.log(r.gAx)), ys = v.map(r => Math.log(r.compartments_per_ms));
    const mx = xs.reduce((a, b) => a + b) / xs.length, my = ys.reduce((a, b) => a + b) / ys.length;
    out.velocity_loglog_slope = xs.reduce((s, x, i) => s + (x - mx) * (ys[i] - my), 0) / xs.reduce((s, x) => s + (x - mx) ** 2, 0);
    out.cable_theory_prediction = 0.5;
  }
  window.__c4 = out;
})();
