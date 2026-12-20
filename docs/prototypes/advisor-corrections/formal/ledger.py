from collect import collect,P,get
import re,sys
data,idx=collect()
lines=['# 按轮查原话','每行链接当轮完整输入、所有可见消息和调用记录。开头截到第一处句末或前 110 字，仅作定位。问号数包含拟稿和自问，不能当作老板实际被追问的次数。秒数是程序等待，非员工工时。小记列仅找字面标记。','','|场次|轮|秒|问号|含“小记”|开头|','|---|---:|---:|---:|---|---|']
for key,v in sorted(idx.items(),key=lambda kv:kv[1]):
    for i,(q,m) in enumerate(data[key],1):
        path=f'{v}/{i}.json'
        s='\n'.join(m)
        head=re.split('(?<=[。！？])',s)[0][:110].replace('\n',' ').replace('|','｜').replace('*','')
        lines.append(f'|[{v} · {key}]({path})|{i}|{get(P/path)["duration_ms"]/1000:.1f}|{s.count("？")}|{"有" if "小记" in s else "—"}|{head}|')
s='\n'.join(lines)+'\n'
if 'build' in sys.argv:(P/'ledger.md').write_text(s)
assert (P/'ledger.md').read_text()==s
