


setwd("c:/Users/24116/Desktop/Bio/step7.免疫细胞和基质细胞的差异分析/Immune")
rt=read.table("heatmap.txt",sep="\t",header=T,row.names=1,check.names=F)
rt=log2(rt+0.001)
outpdf="heatmap.pdf"

library(pheatmap)
Type=read.table("type.txt",sep="\t",header=T,row.names=1,check.names=F)

pdf(outpdf,height=16,width=16)
pheatmap(rt, annotation=Type,
         color = colorRampPalette(c("green", "black", "red"))(50),
         cluster_cols =F,
         fontsize=14,
         fontsize_row=1,
         fontsize_col=3)
dev.off()
