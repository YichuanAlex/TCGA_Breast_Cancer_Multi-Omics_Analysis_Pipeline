

setwd("c:/Users/24116/Desktop/Bio/step11.差异基因的生存分析")

library(survival)
rt=read.table("clinicalExp.txt",header=T,sep="\t",check.names=F)
rt$futime=rt$futime
outTab=data.frame()

for(gene in colnames(rt[,4:ncol(rt)])){
  a=rt[,gene]<=median(rt[,gene])
  diff=survdiff(Surv(futime, fustat) ~a,data = rt)
  pValue=1-pchisq(diff$chisq,df=1)
  outTab=rbind(outTab,cbind(gene=gene,pvalue=pValue))

  fit <- survfit(Surv(futime, fustat) ~ a, data = rt)
  summary(fit)

  if(pValue<0.05){
    if(pValue<0.001){
      pValue="<0.001"
    }else{
      pValue=round(pValue,3)
      pValue=paste0("=",pValue)
    }
	  pdf(file=paste(gene,".survival.pdf",sep=""),
	      width=6,
	      height=6)
	  plot(fit,
	     lwd=2,
	     col=c("red","blue"),
	     xlab="Time (year)",

	     ylab="Survival rate",
	     main=paste(gene,"(p", pValue ,")",sep="")
	  legend("topright",
	       c("High","Low"),
	       lwd=2,
	       col=c("red","blue"))
	  dev.off()
	}
}
write.table(outTab,file="survival.xls",sep="\t",row.names=F,quote=F)
