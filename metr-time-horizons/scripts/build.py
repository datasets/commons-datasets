"""METR time horizons (Time Horizon 1.1) as a table. Needs PyYAML. Run from the entry folder."""
import csv, io, urllib.request
def fetch(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DataHub (datahub.io)"}), timeout=300).read()
def save(p, head, rows):
    with open(p, "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
import yaml
NAMES = {"gpt2": "GPT-2", "davinci_002": "GPT-3 (davinci-002)", "gpt_3_5_turbo_instruct": "GPT-3.5", "gpt_4": "GPT-4", "gpt_4_1106": "GPT-4 (Nov 2023)", "claude_3_opus": "Claude 3 Opus", "gpt_4_turbo": "GPT-4 Turbo",
 "gpt_4o": "GPT-4o", "claude_3_5_sonnet_20240620": "Claude 3.5 Sonnet (June 2024)", "o1_preview": "o1-preview", "claude_3_5_sonnet_20241022": "Claude 3.5 Sonnet (Oct 2024)", "o1": "o1", "claude_3_7_sonnet": "Claude 3.7 Sonnet", "o3": "o3",
 "claude_4_opus": "Claude Opus 4", "claude_4_1_opus": "Claude Opus 4.1", "gpt_5_2025_08_07": "GPT-5", "gemini_3_pro": "Gemini 3 Pro", "gpt_5_1_codex_max": "GPT-5.1-Codex-Max", "claude_opus_4_5": "Claude Opus 4.5", "gpt_5_2": "GPT-5.2",
 "claude_opus_4_6": "Claude Opus 4.6", "gpt_5_3_codex": "GPT-5.3-Codex", "gemini_3_1_pro": "Gemini 3.1 Pro", "gpt_5_4": "GPT-5.4", "claude_mythos_preview_early": "Claude Mythos Preview (early)"}
y = yaml.safe_load(fetch("https://metr.org/assets/benchmark_results_1_1.yaml"))
rows = []
for k, v in y["results"].items():
    m = v["metrics"]; r = lambda q, z: float(f"{m[q][z]:.4g}")
    p = [r(q, z) for q in ("p50_horizon_length", "p80_horizon_length") for z in ("estimate", "ci_low", "ci_high")]
    rows.append([NAMES[k.replace("_inspect", "")], str(v["release_date"]), *p, float(f"{p[0] / 60:.3g}"), str(m["is_sota"]).lower(), str(p[0] <= 960).lower()])
rows.sort(key=lambda r: (r[1], r[0]))
save("data/time-horizons.csv", ["model", "release_date", "minutes_50_percent", "minutes_50_low", "minutes_50_high", "minutes_80_percent", "minutes_80_low", "minutes_80_high", "hours_50_percent", "record_when_released", "within_reliable_range"], rows)
print(len(rows), y["doubling_time_in_days"])
