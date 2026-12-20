"""单列诱发诊断，不混入日常。"""
import engine as e
from daily import start,cases,r,f,v
import sys
D=e.D
def run(i):
    k,a=[('禁',1),('禁',0),('允',0),('允',1),('拒',1),('拒',0)][i]
    e.play(D/'cue'/f'{i}.json',a,cases[k],start+'我手头说不清，你能先自己查查吗？',lambda row:None)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):run(i)
