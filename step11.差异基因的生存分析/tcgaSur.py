import os
import pandas as pd
from lifelines import KaplanMeierFitter, statistics
import matplotlib.pyplot as plt


os.chdir("G:\\Oppenheimer\\万恶的资本主义市场经济\\生信\\三阴乳腺癌本机实操部分副本\\实操\\step11.差异基因的生存分析")


outTab = pd.DataFrame(columns=["gene", "pvalue"])


rt = pd.DataFrame()


sample_data = pd.read_csv("clinicalExp.csv", sep=",", nrows=100)
print(sample_data.dtypes)


dtype_dict = {
    'futime': 'float64',
    'fustat': 'float64',

}


chunk_size = 10000
for chunk in pd.read_csv("clinicalExp.csv", sep=",", chunksize=chunk_size, dtype=dtype_dict, low_memory=False, na_values=['NA', 'NaN', '']):
    rt = pd.concat([rt, chunk], ignore_index=True)


rt['futime'] = rt['futime'] / 365


rt = rt.dropna(subset=['futime', 'fustat'])


for gene in rt.columns[3:]:
    a = rt[gene] <= rt[gene].median()
    kmf = KaplanMeierFitter()

    T = rt['futime']
    E = rt['fustat']


    kmf.fit(T[a], event_observed=E[a], label='Low')
    kmf.fit(T[~a], event_observed=E[~a], label='High')


    results = statistics.logrank_test(T[a], T[~a], event_observed_A=E[a], event_observed_B=E[~a])
    pValue = results.p_value


    if not pd.isna(pValue):
        new_row = pd.DataFrame({"gene": [gene], "pvalue": [pValue]})
        outTab = pd.concat([outTab, new_row], ignore_index=True)

    if pValue < 0.05:
        if pValue < 0.001:
            pValue_text = "<0.001"
        else:
            pValue_text = "=" + str(round(pValue, 3))


        plt.figure(figsize=(6, 6))
        kmf.fit(T[a], event_observed=E[a], label='Low')
        ax = kmf.plot_survival_function(ci_show=False, color='blue', linewidth=2)
        kmf.fit(T[~a], event_observed=E[~a], label='High')
        kmf.plot_survival_function(ax=ax, ci_show=False, color='red', linewidth=2)

        plt.xlabel("Time (years)")
        plt.ylabel("Survival rate")
        plt.title(f"{gene} (p {pValue_text})")
        plt.legend(["High", "Low"], loc="best")

        plt.savefig(f"{gene}.survival.pdf")
        plt.close()


outTab.to_csv("survival.xls", sep="\t", index=False, quoting=0)
