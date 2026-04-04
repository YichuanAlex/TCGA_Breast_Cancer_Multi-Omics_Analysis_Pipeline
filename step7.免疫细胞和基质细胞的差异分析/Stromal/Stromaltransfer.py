import os
import pandas as pd
import numpy as np
from scipy.stats import wilcoxon
from statsmodels.stats.multitest import multipletests


os.chdir("c:/Users/24116/Desktop/Bio/step7.免疫细胞和基质细胞的差异分析")


input_file = "symbol.xls"
score_file = "StromalScore.txt"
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


    con_gene_mean = np.mean(expr_values[:con_num] + 0.1)
    treat_gene_mean = np.mean(expr_values[con_num:] + 0.1)

    logFC = np.log2(treat_gene_mean) - np.log2(con_gene_mean)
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
out_diff.to_csv("StromalDiff.xls", sep="\t", index=False)


if out_diff.empty:
    raise ValueError("No significant differentially expressed genes found.")


print(f"Number of differentially expressed genes: {len(out_diff)}")
print("First few genes in out_diff:")
print(out_diff.head())


diff_genes = out_diff["gene"].tolist()
missing_genes = [gene for gene in diff_genes if gene not in data.index]
if missing_genes:
    print(f"Warning: The following genes are not in the data: {missing_genes}")


heatmap_data = data.loc[out_diff["gene"]]
print("Heatmap data:")
print(heatmap_data.head())
heatmap_data.to_csv("heatmap.txt", sep="\t", header=True, index=True)


type_data = pd.DataFrame({"ID": data.columns, "Type": ["low"] * con_num + ["high"] * treat_num})
type_data.to_csv("type.txt", sep="\t", index=False)
