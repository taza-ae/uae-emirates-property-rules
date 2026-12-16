# %% [markdown]
# # Property rules of the seven UAE emirates: starter notebook
#
# Who may own, registration fees, rent rises and notices in each emirate, each with its official source. Made by
# [Taza](https://taza.ae/). GitHub: [taza-ae/uae-emirates-property-rules](https://github.com/taza-ae/uae-emirates-property-rules)
#
# *Information from public sources, not legal advice. Check the source of a rule before you rely on it.*

# %%
import glob

import pandas as pd

pd.set_option("display.max_colwidth", 120)


def find(name):
    """Path of a file of the dataset on Kaggle; elsewhere its GitHub address."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    if hits:
        return hits[0]
    return f"https://raw.githubusercontent.com/taza-ae/uae-emirates-property-rules/main/{name}"


rules = pd.read_csv(find("rules.csv"))
print(len(rules), "records")
rules.status.value_counts()

# %% [markdown]
# ## One question, seven answers
#
# How far may a landlord raise the rent at renewal? Each emirate answers differently.

# %%
now = rules[rules.status.isin(["current", "gap"]) & (rules.level == "emirate")]
now[now.topic == "rent.increase"][["emirate", "status", "summary_en", "effective_from", "source_urls"]]

# %% [markdown]
# ## The whole grid
#
# Seven emirates by nine questions; "gap" means no readable official source was found.

# %%
grid = now.pivot(index="topic", columns="emirate", values="summary_en").fillna("")
grid

# %% [markdown]
# ## Where the gaps are

# %%
now[now.status == "gap"].groupby("emirate").size().sort_values(ascending=False)

# %% [markdown]
# ## Rules that were replaced
#
# The old rule stays as its own record with the date it ended.

# %%
rules[rules.status == "replaced"][["emirate", "topic", "summary_en", "effective_from", "effective_to"]]
