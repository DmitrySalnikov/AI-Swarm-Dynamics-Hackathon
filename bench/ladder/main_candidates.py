"""Candidates for the main selection (step 3): one task per (generator, rung) at the calibrated parameter value;
rung 4 = RUNG4_N instances of one template.

  python bench/ladder/main_candidates.py            # -> candidates/main.jsonl and candidates/main_plan.md

The parameter value is the calibration choice (calibrate.py: choose) unless overridden in OVERRIDE; generators in
EXCLUDE do not go to step 3 (reason given). Seeds: rung k, instance i -> seed 1000·k + i, so a generator shared between
rungs gives different tasks on different rungs.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "bench" / "ladder"), str(ROOT / "bench" / "ladder" / "generators")]
import calibrate  # noqa: E402
from common import build  # noqa: E402

RUNG4_GEN, RUNG4_N = "la_det_e4", 30
DET_GENS = {"la_det", "la_det_e4", "la_det_e20"}  # one of them is used on rungs 1, 3, 4 (RUNG4_GEN)

OVERRIDE = {
    "la_det_e4": (6, "n=6: 15,514 and 17,661 tok.; n=7 with ~n^3 growth would give ~26k"),
    "bio_gc": (380, "calibration is bimodal (300 nt -> 5.1-5.5k, 400 nt -> 43k); earlier 4 runs "
                    "of this model at 372 nt: median 20,227, CV 0.19"),
    "r2_composite_wall": (8, "2 layers -> 4-7k, 15-40 layers -> 26-27k; fit (22) would give ~26k"),
}
EXCLUDE = {
    "r1_ling_numerals": "length does not grow with p: 3.7-5.8k at p = 6-25",
    "r2_rc_switching": "already at minimum p = 3: 23.8 and 44.5k; at p = 10-24: 48-53k",
    "r2_point_charges": "already at minimum p = 2: 32.5 and 40.7k",
    "r2_decay_chain": "already at minimum p = 2: 32.2 and 33.0k",
    "r2_gas_cycle": "27-33k at p = 8-16, length barely depends on p",
    "r3_eigen": "jump: n = 3 -> 0.7-0.9k, n = 4-5 -> 29-32k",
    "r3_cholesky": "at upper grid bound (n = 10): 7.2-9.1k; ~n^1.1 growth",
    "r2d_ugp_thermodynamics": "UGPhysics: 1/4 correct; reference answers rely on unstated assumptions",
    "r2d_ugp_quantum": "UGPhysics: 1/4 correct (only at p = 2)",
    "r2d_ugp_optics": "UGPhysics: 0/4 correct; under-specified problem statements",
    "r2d_ugp_electromagnetism": "UGPhysics: 0/4 correct; reference treats coil as long solenoid contrary to statement",
    "r2d_ugp_atomic": "UGPhysics: 0/4 correct; disputed reference (NaCl: 2a instead of 2*d111)",
    "r2d_tqa_modern": "TheoremQA modern: 0/3 correct at p = 4-5",
}


def plan():
    gens = calibrate.generators()
    res = calibrate.results(gens)
    rows = []
    for g in gens.values():
        if g.name in DET_GENS and g.name != RUNG4_GEN:
            continue
        best, pstar, model, note = calibrate.choose(g, res)
        value, why = OVERRIDE.get(g.name, (best, f"calibration: {model}, p*~{pstar:.3g}" if pstar else "calibration"))
        rows.append(dict(name=g.name, rungs=g.rungs, value=value, why=why, excluded=EXCLUDE.get(g.name), gen=g))
    return rows


def main():
    rows = plan()
    items, md = [], ["| Generator | Rungs | Value | Reason | In step 3 |", "|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['name']} | {','.join(map(str, r['rungs']))} | {r['value']} | {r['why']} | "
                  f"{'no — ' + r['excluded'] if r['excluded'] else 'yes'} |")
        if r["excluded"]:
            continue
        for k in r["rungs"]:
            if k == 4 and r["name"] != RUNG4_GEN:  # backup templates for rung 4 are run only if the main one fails
                continue
            n = RUNG4_N if k == 4 else 1
            for i in range(n):
                task_id = f"{r['name']}_{i:02d}" if k == 4 else r["name"]
                items.append(build(r["gen"], r["value"], 1000 * k + i, f"ladder_rung_{k}", task_id))
    out = calibrate.CAND / "main.jsonl"
    out.write_text("".join(json.dumps(it, ensure_ascii=False) + "\n" for it in items))
    (calibrate.CAND / "main_plan.md").write_text("\n".join(md) + "\n")
    per = {}
    for it in items:
        per[it["set"]] = per.get(it["set"], 0) + 1
    print(f"{len(items)} candidates -> {out.relative_to(ROOT)}; per rung: {dict(sorted(per.items()))}")


if __name__ == "__main__":
    main()
