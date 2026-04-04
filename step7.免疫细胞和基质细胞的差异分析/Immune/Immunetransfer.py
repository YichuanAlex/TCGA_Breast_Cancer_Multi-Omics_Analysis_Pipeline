import os
import pandas as pd
import numpy as np
from scipy.stats import wilcoxon
from statsmodels.stats.multitest import multipletests


os.chdir("c:/Users/24116/Desktop/Bio/step7.免疫细胞和基质细胞的差异分析/Immune")


input_file = "symbol.xls"
score_file = "ImmuneScore.txt"
fdr_filter = 0.05
logFC_filter = 1


score = pd.read_csv(score_file, sep="\t", header=0)
med = score.iloc[:, 1].median()
con_tab = score[score.iloc[:, 1] < med]
treat_tab = score[score.iloc[:, 1] >= med]
con = con_tab.iloc[:, 0].tolist()
treat = treat_tab.iloc[:, 0].tolist()


rt = pd.read_excel(input_file, header=0, index_col=0)


con = [sample for sample in con if sample in rt.columns]
treat = [sample for sample in treat if sample in rt.columns]

if len(con) == 0 or len(treat) == 0:
    raise ValueError("No matching samples found in the input data for the con or treat groups.")


min_samples = min(len(con), len(treat))
con = np.random.choice(con, min_samples, replace=False)
treat = np.random.choice(treat, min_samples, replace=False)
con_num = len(con)
treat_num = len(treat)

data = rt.loc[:, con.tolist() + treat.tolist()]


results = []
for gene in data.index:
    gene_name = gene.split("|")[0].replace("/", "_")
    expr_values = data.loc[gene].values

    if np.all(expr_values[:con_num] == expr_values[con_num:]):
        continue

    con_gene_mean = np.mean(expr_values[:con_num])
    treat_gene_mean = np.mean(expr_values[con_num:])
    logFC = np.log2(treat_gene_mean + 0.1) - np.log2(con_gene_mean + 0.1)
    p_value = wilcoxon(expr_values[:con_num], expr_values[con_num:], zero_method='zsplit').pvalue
    con_med = np.median(expr_values[:con_num])
    treat_med = np.median(expr_values[con_num:])
    diff_med = treat_med - con_med

    if (logFC > 0 and diff_med > 0) or (logFC < 0 and diff_med < 0):
        results.append([gene, con_gene_mean, treat_gene_mean, logFC, p_value])


out_tab = pd.DataFrame(results, columns=["gene", "conMean", "treatMean", "logFC", "pValue"])
out_tab["fdr"] = multipletests(out_tab["pValue"], method="fdr_bh")[1]


out_tab.to_csv("all.xls", sep="\t", index=False)


out_diff = out_tab[(abs(out_tab["logFC"]) > logFC_filter) & (out_tab["fdr"] < fdr_filter)]
out_diff.to_csv("ImmuneDiff.xls", sep="\t", index=False)
up = out_tab[(out_tab["logFC"] > logFC_filter) & (out_tab["fdr"] < fdr_filter)]
up.to_csv("ImmuneUp.txt", sep="\t", index=False)
down = out_tab[(out_tab["logFC"] < -logFC_filter) & (out_tab["fdr"] < fdr_filter)]
down.to_csv("ImmuneDown.txt", sep="\t", index=False)


print(f"Number of differentially expressed genes: {len(out_diff)}")
if len(out_diff) == 0:
    raise ValueError("No differentially expressed genes found.")


diff_genes = out_diff["gene"].tolist()
missing_genes = [gene for gene in diff_genes if gene not in data.index]
if missing_genes:
    print(f"Missing genes in data: {missing_genes}")


heatmap_data = data.loc[out_diff["gene"]]
print(f"Heatmap data before concatenation:\n{heatmap_data.head()}")


duplicates = heatmap_data.index[heatmap_data.index.duplicated()].tolist()
if duplicates:
    print(f"Duplicate gene names found: {duplicates}")
heatmap_data = heatmap_data[~heatmap_data.index.duplicated(keep='first')]


heatmap_columns = ["ID"] + heatmap_data.columns.tolist()
heatmap_data = pd.DataFrame([heatmap_columns] + heatmap_data.reset_index().values.tolist())
print(f"Heatmap data after concatenation:\n{heatmap_data.head()}")

heatmap_data.to_csv("heatmap.txt", sep="\t", header=False, index=False)


heatmap_df = pd.read_csv("heatmap.txt", sep="\t", header=None)
gene_names = heatmap_df.iloc[1:, 0].tolist()
if len(gene_names) != len(set(gene_names)):
    print("There are duplicate gene names in heatmap.txt")


type_data = pd.DataFrame({"ID": data.columns, "Type": ["low"] * con_num + ["high"] * treat_num})
print(f"Type data:\n{type_data.head()}")
type_data.to_csv("type.txt", sep="\t", index=False)


type_df = pd.read_csv("type.txt", sep="\t")
if type_df.isnull().values.any():
    print("There are missing values in type.txt")
