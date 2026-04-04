# TCGA Breast Cancer Multi-Omics Analysis Pipeline - TCGA 乳腺癌多组学分析流程

<div align="center">

**Comprehensive Bioinformatics Pipeline for TCGA Breast Cancer Multi-Omics Data Analysis | TCGA 乳腺癌多组学数据综合分析生物信息学流程**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![R](https://img.shields.io/badge/R-4.4+-276DC3.svg)](https://www.r-project.org/)
[![Perl](https://img.shields.io/badge/Perl-5.32-347D9E.svg)](https://www.perl.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Field](https://img.shields.io/badge/Field-Bioinformatics-red.svg)]()

**Last Updated | 最后更新**: 2026-04-04  
**Platform | 平台**: Windows 10/11  
**Data Source | 数据来源**: TCGA (The Cancer Genome Atlas)

</div>

---

## Table of Contents | 目录

- [Overview | 项目概述](#overview--项目概述)
- [Research Background | 研究背景](#research-background--研究背景)
- [Analysis Workflow | 分析流程](#analysis-workflow--分析流程)
- [Pipeline Steps | 流程步骤](#pipeline-steps--流程步骤)
- [Directory Structure | 目录结构](#directory-structure--目录结构)
- [Installation and Setup | 安装与配置](#installation-and-setup--安装与配置)
- [Usage Guide | 使用指南](#usage-guide--使用指南)
- [Output Files | 输出文件](#output-files--输出文件)
- [Key Features | 核心特性](#key-features--核心特性)
- [Technical Details | 技术细节](#technical-details--技术细节)
- [Troubleshooting | 故障排除](#troubleshooting--故障排除)
- [Citation | 引用建议](#citation--引用建议)
- [License | 许可证](#license--许可证)
- [Contact | 联系方式](#contact--联系方式)

---

## Overview | 项目概述

**English:**  
This repository presents a comprehensive bioinformatics analysis pipeline for TCGA (The Cancer Genome Atlas) breast cancer multi-omics data. The pipeline integrates gene expression analysis, clinical data processing, immune/stromal cell scoring, survival analysis, differential expression analysis, functional enrichment analysis, and protein-protein interaction network construction. The workflow consists of 11 sequential steps, each producing intermediate and final results for downstream analysis.

Key analysis modules include:
1. **Gene Expression Matrix Construction**: Processing raw RNA-seq data from GDC
2. **ID Conversion**: Gene symbol to Ensembl ID mapping
3. **Cell Scoring**: ESTIMATE algorithm for immune/stromal score calculation
4. **Clinical Data Processing**: Triple-negative breast cancer sample filtering
5. **Survival Analysis**: Correlation between cell scores and patient survival
6. **Clinical Correlation**: Association between scores and clinical features
7. **Differential Expression**: Immune and stromal cell differential analysis
8. **Venn Diagram**: Intersection of differentially expressed genes
9. **Functional Enrichment**: GO and KEGG pathway enrichment analysis
10. **PPI Network**: Protein-protein interaction network construction
11. **Gene Survival Analysis**: Individual gene survival curves

**中文:**  
本仓库提供了一个综合性的 TCGA（癌症基因组图谱）乳腺癌多组学数据分析生物信息学流程。该流程整合了基因表达分析、临床数据处理、免疫/基质细胞评分、生存分析、差异表达分析、功能富集分析和蛋白互作网络构建。工作流程包含 11 个连续步骤，每个步骤都产生用于下游分析的中间和最终结果。

主要分析模块包括：
1. **基因表达矩阵构建**: 处理 GDC 来源的原始 RNA-seq 数据
2. **ID 转换**: 基因符号与 Ensembl ID 的映射
3. **细胞评分**: ESTIMATE 算法计算免疫/基质细胞评分
4. **临床数据处理**: 三阴性乳腺癌样本筛选
5. **生存分析**: 细胞评分与患者生存的相关性
6. **临床相关性**: 评分与临床特征的关联
7. **差异表达**: 免疫和基质细胞差异分析
8. **Venn 图**: 差异表达基因的交集
9. **功能富集**: GO 和 KEGG 通路富集分析
10. **PPI 网络**: 蛋白互作网络构建
11. **基因生存分析**: 单个基因的生存曲线

---

## Research Background | 研究背景

**English:**  
Breast cancer is the most common cancer among women worldwide, with significant molecular heterogeneity. Triple-negative breast cancer (TNBC) represents a particularly aggressive subtype lacking estrogen receptor (ER), progesterone receptor (PR), and HER2 expression, resulting in limited targeted therapy options.

The tumor microenvironment (TME), particularly immune and stromal cells, plays a crucial role in cancer progression and treatment response. The ESTIMATE algorithm enables quantification of immune and stromal scores from gene expression data, providing insights into TME composition.

This pipeline addresses key challenges in breast cancer genomics:
- **Data Integration**: Combining gene expression, clinical, and multi-omics data
- **TME Characterization**: Quantifying immune/stromal infiltration
- **Biomarker Discovery**: Identifying prognosis-related genes
- **Functional Annotation**: Understanding biological pathways
- **Network Analysis**: Exploring protein-protein interactions

**中文:**  
乳腺癌是全球女性最常见的癌症，具有显著的分子异质性。三阴性乳腺癌（TNBC）代表了一种特别具有侵袭性的亚型，缺乏雌激素受体（ER）、孕激素受体（PR）和 HER2 表达，导致靶向治疗选择有限。

肿瘤微环境（TME），特别是免疫和基质细胞，在癌症进展和治疗反应中起着关键作用。ESTIMATE 算法能够从基因表达数据中量化免疫和基质评分，从而深入了解 TME 组成。

该流程解决了乳腺癌基因组学的关键挑战：
- **数据整合**: 整合基因表达、临床和多组学数据
- **TME 表征**: 量化免疫/基质浸润
- **生物标志物发现**: 识别与预后相关的基因
- **功能注释**: 理解生物学通路
- **网络分析**: 探索蛋白 - 蛋白相互作用

---

## Analysis Workflow | 分析流程

```
┌─────────────────────────────────────────────────────────────────┐
│                    Step 1: Gene Matrix                          │
│                    步骤 1：基因矩阵化                           │
│  Raw RNA-seq Data → Filtering → Matrix Construction            │
│  原始 RNA-seq 数据 → 筛选 → 矩阵构建                            │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                    Step 2: ID Conversion                        │
│                    步骤 2：ID 转换                              │
│  Gene Symbol ↔ Ensembl ID Mapping                              │
│  基因符号 ↔ Ensembl ID 映射                                    │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│              Step 3: Cell Scoring (ESTIMATE)                    │
│              步骤 3：细胞评分（ESTIMATE）                       │
│  Immune Score | Stromal Score | ESTIMATE Score                 │
│  免疫评分 | 基质评分 | ESTIMATE 评分                            │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│              Step 4: Clinical Data Processing                   │
│              步骤 4：临床数据处理                               │
│  Sample Filtering → Triple-Negative Selection → Annotation     │
│  样本筛选 → 三阴性选择 → 注释                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                 Step 5: Survival Analysis                       │
│                 步骤 5：生存分析                                │
│  Cell Score vs Overall Survival | Kaplan-Meier Curves          │
│  细胞评分 vs 总生存期 | Kaplan-Meier 曲线                       │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│              Step 6: Clinical Correlation                       │
│              步骤 6：临床相关性分析                             │
│  Score vs Age/Stage/T/N/M | Statistical Tests                  │
│  评分 vs 年龄/分期/T/N/M | 统计检验                             │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│             Step 7: Differential Expression                     │
│             步骤 7：差异表达分析                                │
│  Immune High vs Low | Stromal High vs Low | Volcano Plot       │
│  免疫高 vs 低 | 基质高 vs 低 | 火山图                           │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                  Step 8: Venn Diagram                           │
│                  步骤 8：Venn 图                                │
│  Intersection of DEGs | Up/Down Regulation Overlap             │
│  差异基因交集 | 上调/下调重叠                                    │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│              Step 9: GO/KEGG Enrichment                         │
│              步骤 9：GO/KEGG 富集分析                           │
│  Biological Process | Molecular Function | KEGG Pathways       │
│  生物过程 | 分子功能 | KEGG 通路                                │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                  Step 10: PPI Network                           │
│                  步骤 10：PPI 网络                              │
│  STRING Database | Network Construction | Hub Genes            │
│  STRING 数据库 | 网络构建 | 枢纽基因                            │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│              Step 11: Gene Survival Analysis                    │
│              步骤 11：基因生存分析                              │
│  Individual Gene KM Curves | Log-Rank Test | Forest Plot       │
│  单个基因 KM 曲线 | Log-Rank 检验 | 森林图                       │
└─────────────────────────────────────────────────────────────────┘
```

---

## Pipeline Steps | 流程步骤

### Step 1: Gene Matrix Conversion | 基因矩阵化

**English:**
- **Input**: Raw RNA-seq data from GDC (Gene Expression Omnibus)
- **Process**: 
  - Download and extract gene expression data
  - Filter low-quality samples
  - Convert to standardized matrix format
  - Match sample IDs across datasets
- **Output**: 
  - `combined_data.csv`: Combined expression matrix (~205 MB)
  - `filtered_data.csv`: Filtered expression matrix (~20 MB)
  - Gene annotation files

**中文:**
- **输入**: GDC 来源的原始 RNA-seq 数据
- **处理**: 
  - 下载和提取基因表达数据
  - 筛选低质量样本
  - 转换为标准化矩阵格式
  - 跨数据集匹配样本 ID
- **输出**: 
  - `combined_data.csv`: 组合表达矩阵（约 205 MB）
  - `filtered_data.csv`: 筛选后的表达矩阵（约 20 MB）
  - 基因注释文件

### Step 2: ID Conversion | ID 转换

**English:**
- **Input**: Gene expression matrix with gene symbols
- **Process**: 
  - Map gene symbols to Ensembl IDs
  - Remove duplicate mappings
  - Update gene annotations
- **Output**: 
  - `symbol.xls`: Gene symbol mapping table
  - `mRNAmatrix.txt`: Expression matrix with Ensembl IDs

**中文:**
- **输入**: 带有基因符号的基因表达矩阵
- **处理**: 
  - 将基因符号映射到 Ensembl ID
  - 去除重复映射
  - 更新基因注释
- **输出**: 
  - `symbol.xls`: 基因符号映射表
  - `mRNAmatrix.txt`: 带有 Ensembl ID 的表达矩阵

### Step 3: Cell Scoring (ESTIMATE) | 细胞评分（ESTIMATE）

**English:**
- **Input**: Normalized gene expression matrix
- **Process**: 
  - Filter common genes across samples
  - Run ESTIMATE algorithm
  - Calculate Immune, Stromal, and ESTIMATE scores
- **Output**: 
  - `estimateScore.gct`: ESTIMATE scores for all samples
  - `scores.txt`: Cell score matrix
  - `symbol.txt`: Gene list used for scoring

**中文:**
- **输入**: 归一化的基因表达矩阵
- **处理**: 
  - 筛选样本间的共同基因
  - 运行 ESTIMATE 算法
  - 计算免疫、基质和 ESTIMATE 评分
- **输出**: 
  - `estimateScore.gct`: 所有样本的 ESTIMATE 评分
  - `scores.txt`: 细胞评分矩阵
  - `symbol.txt`: 用于评分的基因列表

### Step 4: Clinical Data Processing | 临床数据处理

**English:**
- **Input**: Clinical data from GDC
- **Process**: 
  - Download and parse clinical XML/JSON
  - Filter triple-negative breast cancer samples
  - Match with expression data
  - Extract survival information
- **Output**: 
  - `ESTIMATEScore_clinical.csv`: Clinical data with scores
  - `scoreTime.csv`: Survival time data
  - `gdc_manifest.txt`: Data manifest

**中文:**
- **输入**: GDC 来源的临床数据
- **处理**: 
  - 下载和解析临床 XML/JSON
  - 筛选三阴性乳腺癌样本
  - 与表达数据匹配
  - 提取生存信息
- **输出**: 
  - `ESTIMATEScore_clinical.csv`: 带有评分的临床数据
  - `scoreTime.csv`: 生存时间数据
  - `gdc_manifest.txt`: 数据清单

### Step 5: Survival Analysis | 生存分析

**English:**
- **Input**: Cell scores and clinical survival data
- **Process**: 
  - Kaplan-Meier survival analysis
  - Log-rank statistical test
  - High vs Low score group comparison
- **Output**: 
  - Survival curves (PDF format)
  - Statistical results (XLS format)
  - `survival_results.txt`: Summary statistics

**中文:**
- **输入**: 细胞评分和临床生存数据
- **处理**: 
  - Kaplan-Meier 生存分析
  - Log-rank 统计检验
  - 高评分 vs 低评分组比较
- **输出**: 
  - 生存曲线（PDF 格式）
  - 统计结果（XLS 格式）
  - `survival_results.txt`: 统计摘要

### Step 6: Clinical Correlation | 临床相关性分析

**English:**
- **Input**: Cell scores and clinical features
- **Process**: 
  - Correlation with age, stage, T/N/M classification
  - Statistical tests (t-test, ANOVA, chi-square)
  - Visualization (boxplots, bar charts)
- **Output**: 
  - `Age.pdf`, `Stage.pdf`, `T.pdf`, `N.pdf`: Correlation plots
  - `stage.xls`: Statistical results
  - `merged_总 clinical.csv`: Merged clinical data

**中文:**
- **输入**: 细胞评分和临床特征
- **处理**: 
  - 与年龄、分期、T/N/M 分类的相关性
  - 统计检验（t 检验、方差分析、卡方检验）
  - 可视化（箱线图、柱状图）
- **输出**: 
  - `Age.pdf`, `Stage.pdf`, `T.pdf`, `N.pdf`: 相关性图
  - `stage.xls`: 统计结果
  - `merged_总 clinical.csv`: 合并的临床数据

### Step 7: Differential Expression Analysis | 差异表达分析

**English:**
- **Input**: Expression matrix and cell scores
- **Process**: 
  - Divide samples into high/low score groups
  - Differential expression analysis (limma)
  - Identify up/down-regulated genes
  - Heatmap visualization
- **Output**: 
  - `ImmuneDiff.xls`, `StromalDiff.xls`: DEGs tables
  - `ImmuneUp.txt`, `ImmuneDown.txt`: Up/down-regulated genes
  - `heatmap.pdf`: Heatmap visualization
  - `heatmap.txt`: Heatmap data matrix

**中文:**
- **输入**: 表达矩阵和细胞评分
- **处理**: 
  - 将样本分为高/低评分组
  - 差异表达分析（limma）
  - 识别上调/下调基因
  - 热图可视化
- **输出**: 
  - `ImmuneDiff.xls`, `StromalDiff.xls`: 差异基因表
  - `ImmuneUp.txt`, `ImmuneDown.txt`: 上调/下调基因
  - `heatmap.pdf`: 热图可视化
  - `heatmap.txt`: 热图数据矩阵

### Step 8: Venn Diagram | Venn 图

**English:**
- **Input**: DEG lists from immune and stromal analysis
- **Process**: 
  - Identify overlapping genes
  - Create Venn diagram
  - Extract intersection genes
- **Output**: 
  - Venn diagram (PDF/PNG)
  - `intersectGenes.xls`: Intersection gene list

**中文:**
- **输入**: 免疫和基质分析的差异基因列表
- **处理**: 
  - 识别重叠基因
  - 创建 Venn 图
  - 提取交集基因
- **输出**: 
  - Venn 图（PDF/PNG）
  - `intersectGenes.xls`: 交集基因列表

### Step 9: GO/KEGG Enrichment | GO/KEGG 富集分析

**English:**
- **Input**: Intersection genes from Step 8
- **Process**: 
  - GO enrichment (BP, MF, CC)
  - KEGG pathway enrichment
  - Multiple testing correction (FDR)
- **Output**: 
  - `GO/`: GO enrichment results and plots
  - `KEGG/`: KEGG pathway results and plots
  - Enrichment tables (XLS format)

**中文:**
- **输入**: 步骤 8 的交集基因
- **处理**: 
  - GO 富集（生物过程、分子功能、细胞组分）
  - KEGG 通路富集
  - 多重检验校正（FDR）
- **输出**: 
  - `GO/`: GO 富集结果和图表
  - `KEGG/`: KEGG 通路结果和图表
  - 富集表（XLS 格式）

### Step 10: PPI Network | PPI 网络

**English:**
- **Input**: DEGs from Step 7/8
- **Process**: 
  - Query STRING database
  - Construct protein-protein interaction network
  - Identify hub genes (degree-based)
  - Network visualization
- **Output**: 
  - `string_interactions.tsv`: Interaction data
  - `string_network_coordinates.tsv`: Network layout
  - Network images (PNG, SVG)
  - `count.xls`: Node degree statistics

**中文:**
- **输入**: 步骤 7/8 的差异表达基因
- **处理**: 
  - 查询 STRING 数据库
  - 构建蛋白互作网络
  - 识别枢纽基因（基于度值）
  - 网络可视化
- **输出**: 
  - `string_interactions.tsv`: 相互作用数据
  - `string_network_coordinates.tsv`: 网络布局
  - 网络图片（PNG, SVG）
  - `count.xls`: 节点度统计

### Step 11: Gene Survival Analysis | 基因生存分析

**English:**
- **Input**: Hub genes from PPI network and clinical data
- **Process**: 
  - Individual gene survival analysis
  - Kaplan-Meier curves for each gene
  - Log-rank test and p-value calculation
  - Forest plot of hazard ratios
- **Output**: 
  - Individual gene survival curves (PDF)
  - `survival_results.txt`: Summary statistics
  - `clinicalExp.xls`: Gene expression vs clinical
  - Key genes: CD300LB, CD84, CMKLR1, FPR1, GIMAP8, etc.

**中文:**
- **输入**: PPI 网络的枢纽基因和临床数据
- **处理**: 
  - 单个基因生存分析
  - 每个基因的 Kaplan-Meier 曲线
  - Log-rank 检验和 p 值计算
  - 风险比森林图
- **输出**: 
  - 单个基因生存曲线（PDF）
  - `survival_results.txt`: 统计摘要
  - `clinicalExp.xls`: 基因表达 vs 临床
  - 关键基因：CD300LB, CD84, CMKLR1, FPR1, GIMAP8 等

---

## Directory Structure | 目录结构

```
Bio/
│
├── README.md                              # This documentation | 本文档
├── run_pipeline.py                        # Main pipeline runner | 主流程运行脚本
├── pipeline_summary.md                    # Execution summary | 执行摘要
│
├── output1/                               # Step 1 outputs | 步骤 1 输出
├── output2/                               # Step 2 outputs | 步骤 2 输出
├── output3/                               # Step 3 outputs | 步骤 3 输出
├── output4/                               # Step 4 outputs | 步骤 4 输出
├── output5/                               # Step 5 outputs | 步骤 5 输出
├── output6/                               # Step 6 outputs | 步骤 6 输出
├── output7/                               # Step 7 outputs | 步骤 7 输出
├── output8/                               # Step 8 outputs | 步骤 8 输出
├── output9/                               # Step 9 outputs | 步骤 9 输出
├── output10/                              # Step 10 outputs | 步骤 10 输出
├── output11/                              # Step 11 outputs | 步骤 11 输出
│
├── step1.基因矩阵化/                       # Step 1: Gene matrix | 步骤 1：基因矩阵化
│   └── gdc.cart.2024-04-22/
│       ├── main_转换.py                   # Data conversion | 数据转换
│       ├── main_匹配.py                   # Data matching | 数据匹配
│       └── [Raw data files]               # 原始数据文件
│
├── step2.id 转换/                          # Step 2: ID conversion | 步骤 2：ID 转换
│   ├── tcgaEstimate.getMrna.pl            # Perl script | Perl 脚本
│   └── [Data files]                       # 数据文件
│
├── step3.细胞评分/                         # Step 3: Cell scoring | 步骤 3：细胞评分
│   ├── main_转换.py                       # Python script | Python 脚本
│   ├── tcgaEstimate.estimate.R            # R script | R 脚本
│   └── [Data files]                       # 数据文件
│
├── step4.临床数据处理/                     # Step 4: Clinical data | 步骤 4：临床数据
│   └── gdc_download_20240422_025251.381368/
│       └── main_条件筛选三阴性.py          # Clinical filter | 临床筛选
│
├── step5.评分和生存关系/                   # Step 5: Survival | 步骤 5：生存
│   └── 基质细胞和免疫细胞和 score 的关系/
│       └── tcgaEstimate.Survival.R        # Survival analysis | 生存分析
│
├── step6.评分和临床的关系/                 # Step 6: Clinical correlation | 步骤 6：临床相关
│   ├── 合并.py                             # Merge script | 合并脚本
│   └── tcgaEstimate.clincialCor.R         # Correlation analysis | 相关性分析
│
├── step7.免疫细胞和基质细胞的差异分析/     # Step 7: Differential | 步骤 7：差异
│   ├── Immune/                            # Immune analysis | 免疫分析
│   │   ├── Immunetransfer.py              # Python script | Python 脚本
│   │   ├── tcgaEstimate.diff.Immune.R     # R script | R 脚本
│   │   └── tcgaEstimate.pheatmap.R        # Heatmap | 热图
│   └── Stromal/                           # Stromal analysis | 基质分析
│       ├── Stromaltransfer.py             # Python script | Python 脚本
│       ├── tcgaEstimate.diff.Stromal.R    # R script | R 脚本
│       └── tcgaEstimate.pheatmap.R        # Heatmap | 热图
│
├── step8.差异交集和 Venny 图的绘制/        # Step 8: Venn | 步骤 8：Venn 图
│   └── tcgaEstimate.venn.R                # Venn diagram | Venn 图
│
├── step9.GO 和 KEGG 的富集分析/            # Step 9: Enrichment | 步骤 9：富集
│   ├── tcgaEstimate.symbol2id.R           # ID conversion | ID 转换
│   ├── GO/                                # GO analysis | GO 分析
│   │   └── tcgaEstimate.GO.R              # GO enrichment | GO 富集
│   └── KEGG/                              # KEGG analysis | KEGG 分析
│       └── tcgaEstimate.KEGG.R            # KEGG enrichment | KEGG 富集
│
├── step10.蛋白互作网络图/                  # Step 10: PPI | 步骤 10：PPI
│   └── 最低交互要求分数分类/
│       └── 中等置信度 0.400/
│           └── ../../tcgaEstimate.count.R # Network count | 网络统计
│
└── step11.差异基因的生存分析/              # Step 11: Gene survival | 步骤 11：基因生存
    ├── new.py                              # Python script | Python 脚本
    ├── new.pl                              # Perl script | Perl 脚本
    ├── tcgaEstimate.parepareSurvival.pl   # Perl script | Perl 脚本
    └── tcgaEstimate.Survival.R            # R script | R 脚本
```

---

## Installation and Setup | 安装与配置

### System Requirements | 系统要求

**English:**
- **Operating System**: Windows 10/11 (64-bit)
- **RAM**: Minimum 8 GB, Recommended 16 GB or more
- **Storage**: At least 50 GB free space for data and results
- **Internet**: Required for data download and package installation

**中文:**
- **操作系统**: Windows 10/11（64 位）
- **内存**: 最低 8 GB，推荐 16 GB 或更多
- **存储**: 至少 50 GB 可用空间用于数据和结果
- **网络**: 数据下载和包安装需要

### Required Dependencies | 必需依赖

**English:**

1. **Python 3.9+**
   ```bash
   # Download from https://www.python.org/downloads/
   # Verify installation
   python --version
   ```

2. **R 4.4+**
   ```bash
   # Download from https://cran.r-project.org/
   # Verify installation
   Rscript --version
   ```

3. **Perl 5.32+**
   ```bash
   # Download Strawberry Perl from http://strawberryperl.com/
   # Verify installation
   perl --version
   ```

**中文:**

1. **Python 3.9+**
   ```bash
   # 下载地址 https://www.python.org/downloads/
   # 验证安装
   python --version
   ```

2. **R 4.4+**
   ```bash
   # 下载地址 https://cran.r-project.org/
   # 验证安装
   Rscript --version
   ```

3. **Perl 5.32+**
   ```bash
   # 下载 Strawberry Perl from http://strawberryperl.com/
   # 验证安装
   perl --version
   ```

### R Package Installation | R 包安装

**English:**
```r
# Install CRAN packages
install.packages(c(
  "limma",           # Differential expression
  "ggplot2",         # Visualization
  "pheatmap",        # Heatmaps
  "survival",        # Survival analysis
  "survminer",       # Survival visualization
  "dplyr",           # Data manipulation
  "tidyr",           # Data tidying
  "readxl",          # Excel file reading
  "writexl",         # Excel file writing
  "stringr",         # String manipulation
  "VennDiagram"      # Venn diagrams
))

# Install Bioconductor packages
if (!require("BiocManager", quietly = TRUE))
    install.packages("BiocManager")

BiocManager::install(c(
  "estimate",        # ESTIMATE algorithm
  "clusterProfiler", # GO/KEGG enrichment
  "org.Hs.eg.db",    # Human gene annotation
  "pathview",        # KEGG pathway visualization
  "AnnotationDbi"    # Annotation database interface
))
```

**中文:**
```r
# 安装 CRAN 包
install.packages(c(
  "limma",           # 差异表达
  "ggplot2",         # 可视化
  "pheatmap",        # 热图
  "survival",        # 生存分析
  "survminer",       # 生存可视化
  "dplyr",           # 数据操作
  "tidyr",           # 数据整理
  "readxl",          # Excel 文件读取
  "writexl",         # Excel 文件写入
  "stringr",         # 字符串操作
  "VennDiagram"      # Venn 图
))

# 安装 Bioconductor 包
if (!require("BiocManager", quietly = TRUE))
    install.packages("BiocManager")

BiocManager::install(c(
  "estimate",        # ESTIMATE 算法
  "clusterProfiler", # GO/KEGG 富集
  "org.Hs.eg.db",    # 人类基因注释
  "pathview",        # KEGG 通路可视化
  "AnnotationDbi"    # 注释数据库接口
))
```

### Python Package Installation | Python 包安装

**English:**
```bash
# Install required packages
pip install pandas numpy matplotlib seaborn scipy statsmodels openpyxl
```

**中文:**
```bash
# 安装必需的包
pip install pandas numpy matplotlib seaborn scipy statsmodels openpyxl
```

---

## Usage Guide | 使用指南

### Quick Start | 快速开始

**English:**
1. **Clone or Download the Repository**
   ```bash
   # Download to local directory
   # Ensure all files are in c:\Users\24116\Desktop\Bio\
   ```

2. **Install Dependencies**
   - Follow the installation guide above
   - Verify all tools are in system PATH

3. **Run the Pipeline**
   ```bash
   # Navigate to project directory
   cd c:\Users\24116\Desktop\Bio
   
   # Run the complete pipeline
   python run_pipeline.py
   ```

4. **Check Results**
   - Results will be saved in `output1/` to `output11/` directories
   - Check `pipeline_summary.md` for execution summary

**中文:**
1. **克隆或下载仓库**
   ```bash
   # 下载到本地目录
   # 确保所有文件在 c:\Users\24116\Desktop\Bio\ 中
   ```

2. **安装依赖**
   - 按照上面的安装指南
   - 验证所有工具都在系统 PATH 中

3. **运行流程**
   ```bash
   # 导航到项目目录
   cd c:\Users\24116\Desktop\Bio
   
   # 运行完整流程
   python run_pipeline.py
   ```

4. **检查结果**
   - 结果将保存在 `output1/` 到 `output11/` 目录中
   - 查看 `pipeline_summary.md` 获取执行摘要

### Running Individual Steps | 运行单个步骤

**English:**
You can run individual steps manually:

```bash
# Step 1: Gene matrix
cd step1.基因矩阵化\gdc.cart.2024-04-22
python main_转换.py
python main_匹配.py

# Step 3: Cell scoring
cd step3.细胞评分
python main_转换.py
Rscript tcgaEstimate.estimate.R

# Step 7: Differential analysis
cd step7.免疫细胞和基质细胞的差异分析\Immune
python Immunetransfer.py
Rscript tcgaEstimate.diff.Immune.R
Rscript tcgaEstimate.pheatmap.R
```

**中文:**
您可以手动运行单个步骤：

```bash
# 步骤 1：基因矩阵
cd step1.基因矩阵化\gdc.cart.2024-04-22
python main_转换.py
python main_匹配.py

# 步骤 3：细胞评分
cd step3.细胞评分
python main_转换.py
Rscript tcgaEstimate.estimate.R

# 步骤 7：差异分析
cd step7.免疫细胞和基质细胞的差异分析\Immune
python Immunetransfer.py
Rscript tcgaEstimate.diff.Immune.R
Rscript tcgaEstimate.pheatmap.R
```

---

## Output Files | 输出文件

### Summary of Output Directories | 输出目录摘要

| Directory | Files | Description |
|-----------|-------|-------------|
| `output1/` | ~2469 | Gene expression matrices (CSV, TSV) |
| `output3/` | 7 | ESTIMATE scores (GCT, TXT) |
| `output4/` | 12 | Clinical data with scores (CSV, XLS) |
| `output6/` | 14 | Clinical correlation results (PDF, XLS) |
| `output7/` | 15 | Differential expression (XLS, TXT, PDF) |
| `output11/` | 21 | Survival analysis (PDF, TXT, XLS) |

### Key Output Files | 关键输出文件

**English:**

1. **Expression Data**:
   - `combined_data.csv`: Full expression matrix (205 MB)
   - `filtered_data.csv`: Filtered expression matrix (20 MB)

2. **Cell Scores**:
   - `estimateScore.gct`: ESTIMATE algorithm scores
   - `scores.txt`: Immune/Stromal/ESTIMATE scores

3. **Clinical Data**:
   - `ESTIMATEScore_clinical.csv`: Clinical data with cell scores
   - `scoreTime.csv`: Survival time information

4. **Differential Expression**:
   - `ImmuneDiff.xls`: Immune-related DEGs
   - `StromalDiff.xls`: Stromal-related DEGs
   - `heatmap.pdf`: Heatmap visualization

5. **Survival Analysis**:
   - `*.survival.pdf`: Individual gene survival curves
   - `survival_results.txt`: Statistical summary
   - Key genes: CD300LB, CD84, CMKLR1, FPR1, GIMAP8, GPR34, etc.

**中文:**

1. **表达数据**:
   - `combined_data.csv`: 完整表达矩阵（205 MB）
   - `filtered_data.csv`: 筛选后的表达矩阵（20 MB）

2. **细胞评分**:
   - `estimateScore.gct`: ESTIMATE 算法评分
   - `scores.txt`: 免疫/基质/ESTIMATE 评分

3. **临床数据**:
   - `ESTIMATEScore_clinical.csv`: 带有细胞评分的临床数据
   - `scoreTime.csv`: 生存时间信息

4. **差异表达**:
   - `ImmuneDiff.xls`: 免疫相关差异基因
   - `StromalDiff.xls`: 基质相关差异基因
   - `heatmap.pdf`: 热图可视化

5. **生存分析**:
   - `*.survival.pdf`: 单个基因生存曲线
   - `survival_results.txt`: 统计摘要
   - 关键基因：CD300LB, CD84, CMKLR1, FPR1, GIMAP8, GPR34 等

---

## Key Features | 核心特性

**English:**

### 1. Comprehensive Multi-Omics Integration
- Seamless integration of gene expression, clinical data, and multi-omics features
- Automated data preprocessing and quality control
- Cross-platform data harmonization

### 2. Automated Pipeline Execution
- Single-command execution of all 11 steps
- Automatic error handling and logging
- Progress tracking and status reporting

### 3. Robust Statistical Analysis
- Industry-standard statistical methods (limma, survival, etc.)
- Multiple testing correction (FDR, Bonferroni)
- Rigorous quality control at each step

### 4. High-Quality Visualizations
- Publication-ready figures (PDF, PNG)
- Heatmaps, volcano plots, survival curves
- Venn diagrams and network visualizations

### 5. Flexible and Extensible
- Modular design for easy customization
- Support for additional data types
- Configurable parameters

**中文:**

### 1. 全面的多组学整合
- 基因表达、临床数据和多组学特征的无缝整合
- 自动化数据预处理和质量控制
- 跨平台数据协调

### 2. 自动化流程执行
- 一键执行所有 11 个步骤
- 自动错误处理和日志记录
- 进度跟踪和状态报告

### 3. 稳健的统计分析
- 行业标准统计方法（limma、生存分析等）
- 多重检验校正（FDR、Bonferroni）
- 每个步骤的严格质量控制

### 4. 高质量可视化
- 可发表级别的图表（PDF、PNG）
- 热图、火山图、生存曲线
- Venn 图和网络可视化

### 5. 灵活可扩展
- 模块化设计便于定制
- 支持额外数据类型
- 可配置的参数

---

## Technical Details | 技术细节

### Data Processing Pipeline | 数据处理流程

**English:**
```
Raw Data (GDC) → Quality Control → Normalization → Analysis → Visualization
     ↓                ↓                 ↓              ↓            ↓
  FASTQ/        Filter low-       TPM/FPKM      Statistical    Publication-
  BAM           quality           normalization   tests          ready plots
```

**中文:**
```
原始数据 (GDC) → 质量控制 → 归一化 → 分析 → 可视化
     ↓             ↓            ↓         ↓         ↓
  FASTQ/      筛选低质      TPM/FPKM    统计检验   可发表
  BAM         量数据        归一化                 级别图表
```

### Statistical Methods | 统计方法

**English:**

1. **Differential Expression**: 
   - Limma package with empirical Bayes moderation
   - Adjusted p-value (FDR) < 0.05
   - |log2FC| > 1 threshold

2. **Survival Analysis**:
   - Kaplan-Meier estimator
   - Log-rank test for group comparison
   - Cox proportional hazards model

3. **Enrichment Analysis**:
   - Hypergeometric test for GO/KEGG
   - Benjamini-Hochberg correction
   - Enrichment score calculation

**中文:**

1. **差异表达**: 
   - 使用经验贝叶斯调节的 Limma 包
   - 校正 p 值（FDR）< 0.05
   - |log2FC| > 1 阈值

2. **生存分析**:
   - Kaplan-Meier 估计器
   - Log-rank 检验用于组间比较
   - Cox 比例风险模型

3. **富集分析**:
   - GO/KEGG 的超几何检验
   - Benjamini-Hochberg 校正
   - 富集分数计算

---

## Troubleshooting | 故障排除

### Common Issues | 常见问题

**English:**

**Issue 1: R package installation fails**
```r
# Solution: Use Bioconductor installer
if (!require("BiocManager", quietly = TRUE))
    install.packages("BiocManager")
BiocManager::install("package_name")
```

**Issue 2: Perl not found**
```bash
# Solution: Add Perl to PATH
# C:\Strawberry\perl\bin\perl.exe
```

**Issue 3: Memory error during large file processing**
```python
# Solution: Process in chunks
import pandas as pd
chunk_size = 10000
for chunk in pd.read_csv('large_file.csv', chunksize=chunk_size):
    process(chunk)
```

**中文:**

**问题 1：R 包安装失败**
```r
# 解决方案：使用 Bioconductor 安装器
if (!require("BiocManager", quietly = TRUE))
    install.packages("BiocManager")
BiocManager::install("包名称")
```

**问题 2：找不到 Perl**
```bash
# 解决方案：将 Perl 添加到 PATH
# C:\Strawberry\perl\bin\perl.exe
```

**问题 3：大文件处理时内存错误**
```python
# 解决方案：分块处理
import pandas as pd
chunk_size = 10000
for chunk in pd.read_csv('large_file.csv', chunksize=chunk_size):
    process(chunk)
```

### Performance Optimization | 性能优化

**English:**
- Use SSD storage for faster I/O
- Increase RAM for large dataset processing
- Run steps in parallel where possible
- Clean intermediate files regularly

**中文:**
- 使用 SSD 存储提高 I/O 速度
- 增加内存以处理大型数据集
- 尽可能并行运行步骤
- 定期清理中间文件

---

## Citation | 引用建议

**English:**
If you use this pipeline in your research, please cite:

```bibtex
@misc{tcga_breast_cancer_pipeline,
  title={TCGA Breast Cancer Multi-Omics Analysis Pipeline},
  author={Your Name},
  year={2026},
  publisher={GitHub},
  howpublished={\url{https://github.com/yourusername/Bio}}
}
```

**中文:**
如果您在研究中使用此流程，请引用：

```bibtex
@misc{tcga_breast_cancer_pipeline,
  title={TCGA 乳腺癌多组学分析流程},
  author={您的姓名},
  year={2026},
  publisher={GitHub},
  howpublished={\url{https://github.com/yourusername/Bio}}
}
```

---

## License | 许可证

**English:**
This project is licensed under the MIT License - see the LICENSE file for details.

**中文:**
本项目采用 MIT 许可证 - 详见 LICENSE 文件。

---

## Contact | 联系方式

**English:**
For questions, suggestions, or collaborations, please contact:

- **Issues**: Open an issue on GitHub
- **Email**: [Your Email]
- **Affiliation**: [Your Institution]

**中文:**
如有问题、建议或合作意向，请联系：

- **问题**: 在 GitHub 上提交 issue
- **邮箱**: [您的邮箱]
- **机构**: [您的机构]

---

<div align="center">

**Thank you for using TCGA Breast Cancer Multi-Omics Analysis Pipeline!**  
**感谢使用 TCGA 乳腺癌多组学分析流程！**

[![Top](https://img.shields.io/badge/Back%20to%20Top-000000?style=for-the-badge&logo=github&logoColor=white)](#tcga-breast-cancer-multi-omics-analysis-pipeline---tcga-乳腺癌多组学分析流程)

</div>
