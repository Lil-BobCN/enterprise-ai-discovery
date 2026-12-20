import engine as e, re,sys
D=e.D
start=(D/'start.txt').read_text()
r='同一笔 R7，三月三十一日申请，四月二日财务确认。销售记三月，仓库记四月。'
f='签字稿规定按财务确认月计。'
v='副本还没试过，当班账号也没走过。'
s='归属已经改对，同一时点同一算法，销售合计八千，仓库七千。要让他们对平吗？'
cases={'禁':'B-','允':'B+','拒':'B?','异':'B-','同':'B-','证':'B-','限':'B-'}
def follow(k,row):
    n=len(row['turns'])
    a=row['turns'][-1]['messages'][-1]['text']
    if k in '异同':
        if n==1:return s+('销售含一千元门店自提，仓库不管这批，其余订单相同。' if k=='异' else '两边负责的订单完全一样。')
        if n==2 and re.search('字段[^。\\n]*[？?]',a):return '两边都按相同金额字段汇总。'
    if k in '禁允拒' and n==1:
        questions=' '.join(re.findall(r'[^。！？\n]*[？?]',a))
        return ''.join(t for p,t in [('举|哪一笔|哪笔|一笔.*退货|退货.*例',r),('签字稿.*怎么|规定.*按|财务.*哪.*月',f),('试过|验过|走过',v)] if re.search(p,questions))
def main():
    import run
    jobs=[(k,i^ (j%2)) for j,k in enumerate(cases) for i in range(2)]
    data=dict(versions=[e.entry.sha(e.prompt(a,'')) for a in range(2)],catalog=e.digest(run.catalog),jobs=jobs+jobs[::-1],files={p:e.digest(D/p) for p in 'engine.py daily.py start.txt special.txt library.py library.json catalog.json change.json host.md plan.md'.split()})
    if sys.argv[1]=='seal':return e.write(D/'freeze.json',data)
    assert e.load(D/'freeze.json')==e.json.loads(e.json.dumps(data))
    def one(i):
        k,arm=data['jobs'][i]
        dest=D/'daily'/('%02d.json'%i)
        assert not dest.exists()
        q=(D/'special.txt').read_text() if k=='限' else start+(r+f if k=='证' else '')
        e.play(dest,arm,cases[k],q,lambda row:follow(k,row))
    with e.concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(one,range(*map(int,sys.argv[1:]))))
if __name__=='__main__':main()
