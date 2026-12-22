"""Counts the human-judgement votes: maps each 'Option A/B/C' answer to its method with results/survey/answer_key.csv."""
import glob, os, re
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

METHODS = ["telea", "lama", "sd_inpaint"]


def run():
    files = sorted(glob.glob("data/respondents/*.csv"))
    if not files:
        print("survey tally skipped: no csv in data/respondents/"); return None
    resp = pd.read_csv(files[0])
    key = pd.read_csv("results/survey/answer_key.csv", dtype={"image": str}).set_index("question")
    # the form calls its columns Q1..Q13, the answer key uses Q01..Q13: rename so they match
    resp = resp.rename(columns={c: f"Q{int(c[1:]):02d}" for c in resp.columns if re.fullmatch(r"Q\d+", c.strip())})
    qcols = [c for c in resp.columns if c in key.index]
    print(f"{len(qcols)} question columns matched the answer key")
    rows = []
    for i, r in resp.iterrows():
        for q in qcols:
            ans = r[q]
            if pd.isna(ans):
                continue
            letter = str(ans).strip()[-1].upper()               # "Option B" -> "B"
            rows.append({"respondent": i + 1, "question": q, "image": key.loc[q, "image"],
                         "ratio": key.loc[q, "ratio"], "winner": key.loc[q, letter]})
    votes = pd.DataFrame(rows)
    os.makedirs("results/tables", exist_ok=True); os.makedirs("results/figures", exist_ok=True)
    votes.to_csv("results/tables/survey_votes_long.csv", index=False)

    overall = votes.winner.value_counts().reindex(METHODS, fill_value=0)
    by_ratio = votes.groupby(["ratio", "winner"]).size().unstack(fill_value=0).reindex(columns=METHODS, fill_value=0)
    by_ratio.loc["all"] = overall
    by_ratio["total"] = by_ratio.sum(axis=1)
    by_ratio.to_csv("results/tables/survey_votes.csv")
    print(f"{resp.shape[0]} respondents, {len(votes)} votes")
    print(by_ratio.to_string())

    fig, ax = plt.subplots(figsize=(7, 4))
    by_ratio[METHODS].plot(kind="bar", ax=ax)
    ax.set_xlabel("mask ratio"); ax.set_ylabel("votes for 'most realistic'")
    ax.set_title(f"Subjective test: {resp.shape[0]} respondents, {len(votes)} votes")
    ax.grid(axis="y", alpha=.3); fig.tight_layout()
    fig.savefig("results/figures/survey_votes.png", dpi=150); plt.close(fig)
    return by_ratio
