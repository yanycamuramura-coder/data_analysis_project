import pathlib
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from  datetime import datetime
import os

os.makedirs("images", exist_ok=True)


#%%
# step1 data acquisition
path = "data/subscribers_list.csv"
df = pd.read_csv(path)

# step2 inspection

#%%
#step3 cleaning and treatment
df.columns = df.columns.str.strip().str.capitalize()

df["Gender"].fillna("UKNOW", inplace=True)

for col in df.columns:
    if df[col].dtype == object:
        df[col] = df[col].apply(lambda x: x.capitalize() if isinstance(x, str) else(x))

#conversion of dates using pd.to_datetime and standardizing their values to only present in the format Y-M-d
df["Last_login"] = pd.to_datetime(df["Last_login"].str.strip(), errors="coerce")
df["Last_login"] = df["Last_login"].dt.floor('D') # type: ignore

#Calculation of the current age of users for deepening in future analyses
df["Dob"] = pd.to_datetime(df["Dob"], format="%Y-%m-%d", errors="coerce")
df["Age"] = df["Dob"].apply(lambda x:(datetime.now() - x).days // 365 )

#%%
#step4 data preparation for Analysis1(Gender in relation to subscription)
#grouped the values and applied the value_counts method to count each gender and convert to percentage using the mul(100) method and finally obtain the distribution of each gender
#the same was applied to the following variables, so that later these values could be used for creating graphs and studies/data analysis
gender_dist = (
    df["Gender"]
    .value_counts(normalize=True)
    .mul(100)
    .reset_index()
)

gender_dist.columns = ["Gender", "Percent"]

conversion = (
    df.groupby("Gender")["Subscriber"]
    .mean()
    .mul(100)
    .reset_index()
    .rename(columns={"Subscriber": "Conversion_rate"})
)

subscribers = (
    df[df["Subscriber"] == True]
    .groupby("Gender")
    .size()
    .reset_index(name="Subscribers")
)

print("total subscribers:", subscribers.sum())

#charts

sns.set_theme(style="whitegrid", context="notebook", font_scale=1.2)
sns.despine(top=True, right=True)
plt.figure(figsize=(5,10))

ax = sns.barplot(data=gender_dist, x="Gender", y="Percent", color="#121C72")
plt.title("Gender Distribution")
plt.xlabel("Gender", loc= "center")
plt.ylabel("Percent%", loc="center")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.3)

for bar in ax.patches:
    ax.set_alpha(0.8)

#chart2
sns.set_theme(style="whitegrid", context="notebook", font_scale=1.2)
sns.despine(top=True, right=True)
plt.figure(figsize=(5,10))

ax = sns.barplot(data=conversion, x="Gender", y="Conversion_rate", color="#121C72")
plt.title("Conversion per Gender")
plt.xlabel("Gender", loc= "center")
plt.ylabel("Conversion Rate", loc="center")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.3)

for bar in ax.patches:
    ax.set_alpha(0.8)

#%%
# data processing for Analysis 2(Education in relation to Subscription)
education_dist = (
    df["Education"]
    .value_counts(normalize=True)
    .mul(100)
    .reset_index()
)

education_dist.columns = ["Education", "Percent"]

ed_conversion = (
    df.groupby("Education")["Subscriber"]
    .mean()
    .mul(100)
    .reset_index()
    .rename(columns={"Education": "Conversion_rate"})
)
ed_conversion.columns = ["Education", "Conversion_rate"]

#chart 2
sns.set_theme(style="whitegrid", context="notebook", font_scale=1.2)
sns.despine(top=True, right=True)
plt.figure(figsize=(5,10))

ax = sns.barplot(data=education_dist, x="Education", y="Percent", color="#121C72")
plt.title("Education Distribution")
plt.xlabel("Education", loc= "center")
plt.ylabel("Percent %", loc="center")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.3)

for bar in ax.patches:
    ax.set_alpha(0.8)

sns.set_theme(style="whitegrid", context="notebook", font_scale=1.2)
sns.despine(top=True, right=True)
plt.figure(figsize=(5,10))

ax = sns.barplot(data=ed_conversion, x="Education", y="Conversion_rate", color="#121C72")
plt.title("Conversion per Education")
plt.xlabel("Education", loc= "center")
plt.ylabel("Conversion Rate", loc="center")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.3)

for bar in ax.patches:
    ax.set_alpha(0.8)

#%%
# data preparation for analysis 3(Age (age group) in relation to subscription)

bins = [0, 10, 21, 60, 120]
labels = ["Child", "Teen", "Adult", "Senior"]
df["Age Category"] = pd.cut(df["Age"], bins=bins ,labels=labels)

Age_dist = (
    df["Age Category"]
    .value_counts(normalize=True)
    .mul(100)
    .reset_index()
)
Age_dist.columns = ["Age Category", "Percent"]


Age_conversion = (
    df.groupby("Age Category")["Subscriber"]
    .mean()
    .mul(100)
    .reset_index()
    .rename(columns={"Age Category": "Conversion_rate"})
)
Age_conversion.columns = ["Age Category", "Conversion_rate"]

#chart3
sns.set_theme(style="whitegrid", context="notebook", font_scale=1.2)
sns.despine(top=True, right=True)
plt.figure(figsize=(5,10))

ax = sns.barplot(data=Age_dist, x="Age Category", y="Percent", color="#121C72")
plt.title("Age Category Distribution")
plt.xlabel("Age Category", loc= "center")
plt.ylabel("Percent", loc="center")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.3)

for bar in ax.patches:
    ax.set_alpha(0.8)

sns.set_theme(style="whitegrid", context="notebook", font_scale=1.2)
sns.despine(top=True, right=True)
plt.figure(figsize=(5,10))

ax = sns.barplot(data=Age_conversion, x="Age Category", y="Conversion_rate", color="#121C72")
plt.title("Conversion per Age Category")
plt.xlabel("Age Category", loc= "center")
plt.ylabel("Conversion Rate", loc="center")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.3)

for bar in ax.patches:
    ax.set_alpha(0.8)

df.sort_values(by="Last_login", inplace=True)
#%%
#data preparation for analysis 4(Inactivity Trend by Gender):

df["Last_lg_day"] = df["Last_login"].dt.day  # type: ignore

df["Last_lg_day"] = df["Last_login"].dt.day # type: ignore

df_begin = df[df["Last_lg_day"] <= 10]
df_midle = df[(df["Last_lg_day"] > 10) & (df["Last_lg_day"] <= 20)]
df_end   = df[df["Last_lg_day"] > 20]

Fases = {
    "Begin Of The Month": df_begin,
    "Midle Of The Month": df_midle,
    "End of The Month": df_end
}

dfs = []

for fase, df_data in Fases.items():
    grouped = (
        df_data.groupby("Gender")
        .size()
        .reset_index(name="Users")
    )
    grouped["Phase"] = fase
    dfs.append(grouped)

df_grouped = pd.concat(dfs, ignore_index=True)

# chart
sns.set_theme(style="whitegrid")

for gen in df_grouped["Gender"].unique():
    subset = df_grouped[df_grouped["Gender"] == gen]

    plt.figure(figsize=(5,10))
    ax = sns.lineplot(
        data=subset,
        x="Phase",
        y="Users",
        marker="o"
    )
    plt.title(f"{gen} Gender Inactivity By Month Phase")
    plt.ylabel("Users")
    plt.xticks(rotation=45)
    plt.tight_layout()

    #chart2
    plt.figure(figsize=(5,10))
    ax = sns.lineplot(
        data=subset,
        x="Phase",
        y="Users",
        hue="Gender",
    )

    plt.title("Gender Inactivity By Month Phase")
    plt.ylabel("Users")
    plt.xticks(rotation=45)
    plt.tight_layout()
#%%
# preparing data for analysis 5 (final)(Inactivity trend in relation to hue=Subscriber):

df["Subscriber"] = df["Subscriber"].map({
    True: "Subscribed",
    False: "Non Subscribed",
    1: "Subscribed",
    0: "Non Subscribed"
})

df["Last_lg_day"] = df["Last_login"].dt.day

df_begin = df[df["Last_lg_day"] <= 10]
df_midle = df[(df["Last_lg_day"] > 10) & (df["Last_lg_day"] <= 20)]
df_end   = df[(df["Last_lg_day"] > 20) & (df["Last_lg_day"] <=31)]

Fases = {
    "Begin Of The Month": df_begin,
    "Midle Of The Month": df_midle,
    "End of The Month": df_end
}

dfs2 = []

for fase, df_data in Fases.items():
    grouped = (
        df_data.groupby("Subscriber")
        .size()
        .reset_index(name="Users")
    )
    grouped["Phase"] = fase
    dfs2.append(grouped)

df_grouped = pd.concat(dfs2, ignore_index=True)

print(df_grouped)
#  chart
order = [
    "Begin Of The Month",
    "Midle Of The Month",
    "End of The Month"
]
sns.set_theme(style="whitegrid")

for sub in df_grouped["Subscriber"].unique():
    subset = df_grouped[df_grouped["Subscriber"] == sub]
    
    plt.figure(figsize=(5,10))
    ax = sns.lineplot(
        data=subset,
        x="Phase",
        y="Users",
        marker="o",
        sort=False
    )

    plt.title(f"{sub}  Inactivity By Month Phase")
    plt.ylabel("Users")
    plt.xticks(rotation=45)
    plt.tight_layout()


for fig_num in plt.get_fignums():
    plt.figure(fig_num)
    plt.show(block=False)

for i, fig_num in enumerate(plt.get_fignums(), start=1):
    fig = plt.figure(fig_num)
    fig.savefig(f"images/chart_{i}.png", dpi=300)