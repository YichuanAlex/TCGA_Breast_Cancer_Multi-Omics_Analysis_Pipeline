


setwd("c:/Users/24116/Desktop/Bio/step5.评分和生存关系/基质细胞和免疫细胞和score的关系")

library(survival)
rt=read.table("survival.txt",header=T,sep="\t",check.names=F)
rt$futime=rt$futime
outTab=data.frame()

for(gene in colnames(rt[,4:ncol(rt)])){
  a=rt[,gene]<=median(rt[,gene])
  diff=survdiff(Surv(futime, fustat) ~a,data = rt)
  pValue=1-pchisq(diff$chisq,df=1)
  outTab=rbind(outTab,cbind(gene=gene,pvalue=pValue))
  pValue=round(pValue,3)


  fit <- survfit(Surv(futime, fustat) ~ a, data = rt)
  summary(fit)

  pdf(file=paste(gene,".survival.pdf",sep=""),
      width=6,
      height=6)
  plot(fit,
     lwd=2,
     col=c("red","blue"),
     xlab="Time (year)",
     mark.time=T,
     ylab="Survival rate",
     main=paste(gene,"(p=", pValue ,")",sep="") )
  legend("topright",
       c("High","Low"),
       lwd=2,
       col=c("red","blue"))
  dev.off()
}
write.table(outTab,file="survival.xls",sep="\t",row.names=F,quote=F)
