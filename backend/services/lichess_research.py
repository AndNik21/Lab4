from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import norm

path = Path("games.csv")

raw = pd.read_csv(path)
games = raw[["id", "turns", "winner"]].copy()
games["turns"] = pd.to_numeric(games["turns"], errors="coerce")

valid = (
    games["id"].notna()
    & games["turns"].gt(0)
    & games["turns"].mod(1).eq(0)
    & games["winner"].isin(["white", "black", "draw"])
)
games = games.loc[valid].copy()

duplicates = games.loc[games["id"].duplicated(keep=False)]
assert duplicates.groupby("id")[["turns", "winner"]].nunique().le(1).all().all()

games = games.drop_duplicates("id").copy()
games["is_draw"] = games["winner"].eq("draw").astype(int)

starts = ((games["turns"].astype(int) - 1) // 20) * 20 + 1
games["bin_start"] = starts.clip(upper=141)
summary = games.groupby("bin_start")["is_draw"].agg(
    games="size", draws="sum", rate="mean"
)
labels = [f"{i}–{i + 19}" if i < 141 else "141+" for i in summary.index]
summary.index = labels
print(summary.to_string(formatters={"rate": "{:.2%}".format}))

fig, ax = plt.subplots(figsize=(10, 4.7))
bars = ax.bar(labels, summary["rate"] * 100, color="#26755c")
ax.bar_label(bars, labels=[f"n={n:,}".replace(",", " ") for n in summary["games"]], padding=5)
ax.set(xlabel="Длина партии, полуходы", ylabel="Доля ничьих, %",
       title="Доля ничьих по итоговой длине партии")
ax.set_ylim(0, (summary["rate"] * 100).max() * 1.24)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("draw_probability.png", dpi=170)
plt.show()

x = games["turns"].to_numpy() / 10
y = games["is_draw"].to_numpy()
X = np.column_stack([np.ones(len(x)), x])

def loss(beta):
    eta = X @ beta
    return np.sum(np.logaddexp(0, eta) - y * eta)

def gradient(beta):
    return X.T @ (expit(X @ beta) - y)

def information(beta):
    p = expit(X @ beta)
    return X.T @ ((p * (1 - p))[:, None] * X)

fit = minimize(loss, [-3, 0], jac=gradient, hess=information, method="trust-exact")
assert fit.success or np.linalg.norm(gradient(fit.x), ord=np.inf) < 1e-4
cov = np.linalg.inv(information(fit.x))
beta = fit.x[1]
se = np.sqrt(cov[1, 1])
p_value = norm.sf(beta / se)
lower, upper = np.exp(beta + np.array([-1, 1]) * norm.ppf(0.975) * se)