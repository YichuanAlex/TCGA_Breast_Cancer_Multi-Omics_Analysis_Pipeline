import pandas as pd
import gseapy as gp
from gseapy.plot import barplot, dotplot
import os


os.chdir("G:\\Oppenheimer\\万恶的资本主义市场经济\\生信\\三阴乳腺癌本机实操部分副本\\实操\\step9.GO和KEGG的富集分析\\GO")


rt = pd.read_csv("id.txt", sep="\t")
rt = rt.dropna(subset=['entrezID'])

rt['entrezID'] = rt['entrezID'].astype(int).astype(str)
gene_list = rt['entrezID'].tolist()


print(f"Gene list length: {len(gene_list)}")


print("Sample gene IDs:", gene_list[:5])


databases = [
    'GO_Biological_Process_2021', 'GO_Cellular_Component_2021', 'GO_Molecular_Function_2021',
    'KEGG_2021_Human', 'Reactome_2021', 'WikiPathways_2021_Human',
    'MSigDB_Hallmark_2020', 'DisGeNET', 'NCI_Nature_2016'
]


for db in databases:
    try:
        enr = gp.enrichr(gene_list=gene_list,
                         organism='human',
                         gene_sets=db,
                         cutoff=1,
                         outdir='.',
                         verbose=True)


        if not enr.results.empty:
            enr.results.to_csv(f'{db}_enrichment_results.csv', sep='\t', index=False)
            print(f"Results for {db} saved.")


            barplot(enr.results, title=f'Barplot of {db} Enrichment Analysis', ofname=f'{db}_barplot.png', dpi=600)


            dotplot(enr.results, title=f'Dotplot of {db} Enrichment Analysis', ofname=f'{db}_dotplot.png', dpi=600)
        else:
            print(f"No significant terms found for {db}.")
    except Exception as e:
        print(f"An error occurred for {db}: {e}")