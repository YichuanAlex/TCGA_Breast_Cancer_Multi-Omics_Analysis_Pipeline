



library("limma")

setwd("c:/Users/24116/Desktop/Bio/step7.免疫细胞和基质细胞的差异分析/Immune")
inputFile="symbol.txt"
scoreFile="ImmuneScore.txt"
fdrFilter=0.05
logFCfilter=1


score=read.table(scoreFile,sep="\t",header=T,check.names=F)

med=median(score[,2])
conTab=score[score[,2]<med,]
treatTab=score[score[,2]>=med,]
con=as.vector(conTab[,1])
treat=as.vector(treatTab[,1])
conNum=length(con)
treatNum=length(treat)


outTab=data.frame()
grade=c(rep(1,conNum),rep(2,treatNum))
rt=read.table(inputFile,sep="\t",header=T,check.names=F)
rt=as.matrix(rt)
rownames(rt)=rt[,1]
exp=rt[,2:ncol(rt)]
dimnames=list(rownames(exp),colnames(exp))
data=matrix(as.numeric(as.matrix(exp)),nrow=nrow(exp),dimnames=dimnames)
data=avereps(data)
data=data[rowMeans(data)>0.1,]
data=cbind(data[,con],data[,treat])


for(i in row.names(data)){
  geneName=unlist(strsplit(i,"\\|",))[1]
  geneName=gsub("\\/", "_", geneName)
  rt=rbind(expression=data[i,],grade=grade)
  rt=as.matrix(t(rt))
  wilcoxTest<-wilcox.test(expression ~ grade, data=rt)
  conGeneMeans=mean(data[i,1:conNum])
  treatGeneMeans=mean(data[i,(conNum+1):ncol(data)])
  logFC=log2(treatGeneMeans)-log2(conGeneMeans)
  pvalue=wilcoxTest$p.value
  conMed=median(data[i,1:conNum])
  treatMed=median(data[i,(conNum+1):ncol(data)])
  diffMed=treatMed-conMed
	if( ((logFC>0) & (diffMed>0)) | ((logFC<0) & (diffMed<0)) ){
		  outTab=rbind(outTab,cbind(gene=i,conMean=conGeneMeans,treatMean=treatGeneMeans,logFC=logFC,pValue=pvalue))
	 }
}
pValue=outTab[,"pValue"]
fdr=p.adjust(as.numeric(as.vector(pValue)),method="fdr")
outTab=cbind(outTab,fdr=fdr)


write.table(outTab,file="all.xls",sep="\t",row.names=F,quote=F)


outDiff=outTab[( abs(as.numeric(as.vector(outTab$logFC)))>logFCfilter & as.numeric(as.vector(outTab$fdr))<fdrFilter),]
write.table(outDiff,file="ImmuneDiff.xls",sep="\t",row.names=F,quote=F)
up=outTab[( as.numeric(as.vector(outTab$logFC))>logFCfilter & as.numeric(as.vector(outTab$fdr))<fdrFilter),]
write.table(up,file="ImmuneUp.txt",sep="\t",row.names=F,quote=F)
down=outTab[( as.numeric(as.vector(outTab$logFC))< -logFCfilter & as.numeric(as.vector(outTab$fdr))<fdrFilter),]
write.table(down,file="ImmuneDown.txt",sep="\t",row.names=F,quote=F)


heatmap=rbind(ID=colnames(data[as.vector(outDiff[,1]),]),data[as.vector(outDiff[,1]),])
write.table(heatmap,file="heatmap.txt",sep="\t",col.names=F,quote=F)
Type=c(rep("low",conNum),rep("high",treatNum))
names(Type)=colnames(data)
Type=as.data.frame(Type)
Type=cbind(ID=rownames(Type),Type)
write.table(Type,file="type.txt",sep="\t",row.names=F,quote=F)
