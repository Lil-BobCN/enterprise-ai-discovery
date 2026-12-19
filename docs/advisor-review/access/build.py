import json,pathlib,subprocess
p=pathlib.Path(__file__).parent
s=subprocess.check_output(['git','show','018372f:skills/enterprise-discovery/SKILL.md']).decode().splitlines()
a=s[33]
b=a.replace('未表态不问是否愿意找人，也不附“如果愿意”的转发话术','仅当目标已清楚、别人能补决定性事实且没有更轻办法时，未表态可问一次是否方便请该岗位核实，不附转发话术')
c='如果老板已经说完了他知道的情况，请告诉他目前能得出什么结论，还差什么信息，有了它又能决定什么。老板没有表示愿意找同事时，不要询问他是否愿意，也不要先写转发给同事的话。他继续交谈也没有表示愿意转问。如果他拒绝，就停止这一请求。查表和汇总由你负责。只有在老板明确愿意、目标已经清楚、同事能补上必要的新事实时，才写一条可以转发的问题，交代由谁在内部核对什么，怎样区分不同情况。只在本次对话可以接收核对结果时，才写清获准带回的最少结论和使用限制。允许对方没有记录或不方便分享。'
d=c.replace('老板没有表示愿意找同事时，不要询问他是否愿意，也不要先写转发给同事的话。','老板没有表示愿意找同事时，如果目标明确，只有那个岗位能补上改变选择的事实，也没有更省事的办法，你可以问一次是否方便请该岗位核实。先不要写转发给同事的话。')
variants={k:s[7]+'\n'+s[29]+'\n'+v for k,v in zip('ABCD',[a,b,c,d])}
base='我是维修铺老板。昨晚只要送来的合格件超过20件我就得另排人手，20件不用。接单系统显示昨晚受理19件。我只知道这些，收货员在岗，门口还会留一联纸票。这里可以讨论汇总数。现在能定吗？'
cases={'ask'+str(i):[list('ABCD') if i==0 else ['A','D'],[base+more]] for i,more in enumerate(['','我不想找同事核实。','我愿意问收货员。'])}
for name,value in [('variants',variants),('cases',cases)]:
 (p/(name+'.json')).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
