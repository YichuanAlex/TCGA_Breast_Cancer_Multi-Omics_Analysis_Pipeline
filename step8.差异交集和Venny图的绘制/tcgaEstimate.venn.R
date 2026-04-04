

library(VennDiagram)
setwd("c:/Users/24116/Desktop/Bio/step8.差异交集和Venny图的绘制")


files=c("StromalUp.txt","ImmuneUp.txt")
targetList=list()
for(i in 1:length(files)){
    inputFile=files[i]
    rt=read.table(inputFile,header=T)
    header=unlist(strsplit(inputFile,"Up|\\.|\\-"))
    targetList[[header[1]]]=as.vector(rt[,1])
    uniqLength=length(unique(as.vector(rt[,1])))
    print(paste(header[1],uniqLength,sep=" "))
}
venn.diagram(targetList,filename="up.tiff",imagetype = "tiff",main="Up",main.cex = 2,
             fill=rainbow(length(targetList)),cat.cex=1)
upGenes=Reduce(intersect,targetList)


files=c("StromalDown.txt","ImmuneDown.txt")
targetList=list()
for(i in 1:length(files)){
    inputFile=files[i]
    rt=read.table(inputFile,header=T)
    header=unlist(strsplit(inputFile,"Down|\\.|\\-"))
    targetList[[header[1]]]=as.vector(rt[,1])
    uniqLength=length(unique(as.vector(rt[,1])))
    print(paste(header[1],uniqLength,sep=" "))
}
venn.diagram(targetList,filename="down.tiff",imagetype = "tiff",main="Down",main.cex = 2,
             fill=rainbow(length(targetList)),cat.cex=1)
downGenes=Reduce(intersect,targetList)


upGenes=cbind(upGenes,"up")
downGenes=cbind(downGenes,"down")
intersectGenes=rbind(upGenes,downGenes)
colnames(intersectGenes)=c("Gene","Regulation")
write.table(file="intersectGenes.txt",intersectGenes,sep="\t",quote=F,row.names=F)
