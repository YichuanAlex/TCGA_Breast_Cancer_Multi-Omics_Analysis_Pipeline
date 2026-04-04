




setwd("c:/Users/24116/Desktop/Bio/step9.GO和KEGG的富集分析")

library("org.Hs.eg.db")
rt=read.table("intersectGenes.txt",sep="\t",check.names=F,header=T)
genes=as.vector(rt[,1])
entrezIDs <- mget(genes, org.Hs.egSYMBOL2EG, ifnotfound=NA)
entrezIDs <- as.character(entrezIDs)
out=cbind(rt,entrezID=entrezIDs)
write.table(out,file="id.txt",sep="\t",quote=F,row.names=F)
