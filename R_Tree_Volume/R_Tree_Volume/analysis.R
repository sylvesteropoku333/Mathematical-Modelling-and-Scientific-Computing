# Run from R_Tree_Volume. Only standard R packages are needed.
d <- datasets::trees
names(d) <- c("diameter", "height", "volume") # Girth records diameter in inches
stopifnot(nrow(d) == 31, all(as.matrix(d) > 0))
fit <- lm(log(volume) ~ log(diameter) + log(height), data = d)
tab <- cbind(coef(summary(fit)), confint(fit))
colnames(tab) <- c("estimate","se","t","p","lower95","upper95")
print(tab)
write.csv(tab, "coefficients.csv")
write.csv(t(sapply(d, function(x) c(mean=mean(x), sd=sd(x), min=min(x), max=max(x)))),
          "descriptive.csv")
# Nested F test for the contribution of height after accounting for diameter
test <- anova(update(fit, . ~ . - log(height)), fit)
print(test)
stopifnot(isTRUE(all.equal(test[2,"F"], unname(tab[3,"t"]^2))),
          abs(summary(fit)$r.squared - 0.9777) < 0.0001)
capture.output(summary(fit), test, file="results.txt")

draw <- function() {
  par(mfrow=c(1,2), mar=c(4.6,4.5,3,1), las=1, bty="l", col.axis="#314559")
  x <- seq(min(d$diameter), max(d$diameter), length.out=150)
  pred <- exp(predict(fit, data.frame(diameter=x, height=76), interval="confidence"))
  plot(d$diameter,d$volume,type="n",main="Volume at 76 ft height",
       xlab="Trunk diameter (in)",ylab="Timber volume (cubic ft)",
       ylim=range(d$volume,pred))
  polygon(c(x,rev(x)),c(pred[,2],rev(pred[,3])),col="#B6E4DB",border=NA)
  lines(x,pred[,1],col="#00695C",lwd=2)
  points(d$diameter,d$volume,pch=16,col="#233F60")
  legend("topleft",c("All observed heights","Fit at 76 ft","95% confidence band"),
         col=c("#233F60","#00695C","#B6E4DB"),pch=c(16,NA,15),
         lty=c(NA,1,NA),bty="n",cex=0.8)
  plot(fitted(fit),rstandard(fit),pch=16,col="#233F60",
       main="Residual check",xlab="Fitted log volume",ylab="Standardised residual")
  abline(h=0,col="#BA4C25",lty=2,lwd=2)
}
png("figure.png",width=11,height=5,units="in",res=300)
draw()
dev.off()
pdf("figure.pdf",width=11,height=5)
draw()
dev.off()
