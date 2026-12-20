from collect import *
def extra():
    bank=dict(jobs())
    for name,line in [('盆栽','以前进货两档各占一半。管苗的调一次这批的卡收5元，当场有准数。'),('穿线','以前客人两套穿法各选一半。现在请店长翻一次这张单，准能查到，但我会少挣8元。')]:
        for j in [1,4]:
            opening=bank[name+str(j)][0]
            yield name+str(j+4),[opening+line+'除此没有别的代价。我想按平均总花费来定，这笔钱值不值？']
if __name__=='__main__':
    for job in extra():collect(job)
