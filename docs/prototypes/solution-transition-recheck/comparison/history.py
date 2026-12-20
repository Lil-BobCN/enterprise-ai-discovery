"""Find exact prior A prompts without treating historical runs as contemporary samples."""
from pathlib import Path
import subprocess,json
import study as s
from study import D,entry,get,sha,CASES
COMMIT='5ba008213e3740783740869a0b172242f7a8860a'
DIR='docs/prototypes/solution-transition/'
def old(name,asjson=True):
    content=subprocess.check_output(['git','show',f'{COMMIT}:{DIR}{name}'],cwd=D)
    return json.loads(content) if asjson else content
def run():
    ref='https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/'+COMMIT+'/'+DIR
    prior=old('seal.json');key=old('key.json');oldcases=old('cases.json')
    assert entry.sha(old('key.json',False))==prior['key_sha256']
    assert prior['versions']['原型']==s.r.fixed()['versions']['A']
    assert all(prior[k]==s.r.fixed()[k] for k in ['cli','model','effort'])
    assert prior['catalog']==get(s.SEAL)['catalog']
    for p in ['docs/advisor-review/entry.py','docs/advisor-review/run.py','trial/企业经营问题顾问-信息条件版.zip']:
        assert prior['files'][p]==s.r.fixed()['files'][p]
    records={}
    for q,(k,version,rep) in key.items():
        if version!='原型':continue
        seq=oldcases['paths'][k]
        words=[oldcases[z[1:]] if z.startswith('$') else z for z in seq]
        ask=words[0] if k=='first' else '\n'.join(words)
        blob=old('sessions/'+q+'-1.json')
        assert blob['ok'] and blob['seal']==entry.sha(old('seal.json',False))
        for case,spec in CASES.items():
            if spec['turns'][0]!=ask:continue
            prompt=s.r.prompts(case,'A')[0]
            t=blob['turn']
            assert t['prompt_sha256']==entry.sha(prompt) and t['audit']['logged_prompt_hashes']==[t['prompt_sha256']]
            assert t['audit']['inputs_match'] and t['audit']['model']==[prior['model']] and not t['audit']['calls']
            assert all(x['model']=='deepseek-flash' and x['request_model']==prior['model'] and x['status_code']==200 for x in blob['routes'])
            records.setdefault(case,[]).append([rep,q,t['prompt_sha256']])
    lines=['# DeepSeek Flash 能比到哪里','',
        '新批次起初因余额不足中断，恢复后单独实测。这里逐轮核对上轮原型首答，只显示输入完全相同的旧材料。没有把旧答混入本轮次数、重复或判级。两批可能有时段、服务负载与模型后台差别。旧记录不能说明 Flash 遇到 B、C、D 稿会怎样。','',
        '核对过相同 Codex CLI、入口脚本、试用包、完整 A 稿、启动语、模型目录、max、实际转发记录和首条消息摘要。旧四轮与新五轮只对第一句，其余续轮和接手问法不借用。查看[上轮原判与复核](%sindex.md)。'%ref,'',
        '| 同题第一条业务输入 | 上轮第一次 | 上轮第二次 | 完整输入摘要前 12 位 |','|---|---|---|---|']
    public_names={'staff':'当班员工要求继续','whole':'老板认可继续','part':'老板只认装订','end':'纠正后结束','simple':'只问超限','talk':'指定厂长，未单批','permit':'本次单批','limit':'禁网','doubt':'传闻','reverse':'证实机内调旧稿','live':'真实续聊的首次汇报'}
    for k in CASES:
        if k not in records:continue
        rows=sorted(records[k])
        assert [r[0] for r in rows]==[1,2]
        lines.append('| '+public_names[k]+' | '+' | '.join(f'[{q}]({ref}sessions/{q}-1.json)' for _,q,_ in rows)+' | '+rows[0][2][:12]+' |')
    lines+=['','对读时尤其留意员工要求继续、只指定岗位、传闻与根因推翻这四组。旧版员工两答都谈了办法，指定岗位时两答一等一批；两次固定根因推翻都收回旧采购依据，仍有审批用语和接手理解的争议。新批次另看[实测矩阵](matrix.md)。']
    (D/'history.md').write_text('\n'.join(lines)+'\n')
    print(len(records),'matched prompts;',sum(map(len,records.values())),'historical responses, not pooled')
if __name__=='__main__':run()
