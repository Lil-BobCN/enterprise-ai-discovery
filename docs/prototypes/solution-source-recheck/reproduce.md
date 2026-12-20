# 复核方法

先下载并双击同目录的「方案查证复验.html」。上面能改条件，下面选择当批实际原答。未显示分组也可能从答复猜到版本。阅读过程以每个会话的 JSON 为准，页面只展示可见发言与资料库回执，不展示所有客户端工具代码。

## 离线核对

保留仓库原路径，在本目录用 Python 3.11 或更高版本执行。无需模型、转发服务、网络或第三方包。

```sh
python3 -B audit.py
shasum -a 256 -c SHA256SUMS
```

第一个命令复算两批事前文件指纹、试用包内外逐字一致、全部分组及重复、业务原话、当轮输入与续问、隔离与模型日志、逐条检索与原文返回、匿名稿、索引及两批会话不重复等。对中断记录不要求存在成功终答。首批封存时的 lab.py verify 只接受整批成功，所以这里用可审计中断的 audit.py。第二个命令在 Linux 可改用 sha256sum -c SHA256SUMS。生成索引和离线页分别用 python3 -B audit.py write 与 python3 -B viewer.py，会覆盖生成文件。

## 查一条建议

1. 分别看[首批匿名初判](blind.md)、[复验匿名初判](repeat/blind.md)，再对[首批索引](index.md)和[复验索引](repeat/index.md)。一行对应一个隔离会话，右端能打开会话记录。业务输入在 [cases.json](cases.json)，每轮话只在该轮送出。
2. 实际首轮输入用 [lab.py](lab.py) 的 prompts 函数原样重建。直接聊天只给业务输入。其余先读[主干试用包](../../../trial/企业经营问题顾问-信息条件版.zip)中的 enterprise-discovery/SKILL.md，依组别接[新增段](delta.txt)或不加，再接[入口](../../advisor-review/entry.py)的 PREFIX 和同一业务输入。加段组比现版多 184 个字符（含换行）。在本目录执行下面这段可选任一代号，打印该会话全部逐轮输入。

```sh
python3 -B - <<'PY'
from lab import D, load, prompts
code = 'R145'
folder = D if code.startswith('R') else D / 'repeat'
for text in prompts(load(folder / 'seal.json')['order'][code]):
    print(text)
PY
```

3. 每轮 messages 是所有过程与最终发言，sequence 在其间标出资料库的调用和完成，reads 是服务实际受理的完整返回。并行请求的受理顺序可以不同。client 保存模型使用的客户端查找工具、调用代码和转回的输出。自写的猜测或搜索词不是查到的原文。可核对题名、具体打开的条目和收到的完整文字。回执中已有编者定位和译述，见[原件边界](sources.md)。
4. audit 保留隔离、路由配置和输入摘要，routes 是本机转发日志摘要。日志没有保留账户标识、密钥、私有目录和模型内部推理。可见对话能复核，不等于保有服务后台的全部隐含指令、快照或每次请求原始网络包。审计通过不代表论证正确。
5. 酒店题在正文中给 H8 定义时，工具中 H8 仍为同一短摘。开四条不增添新正文。H7 若取回则另有方法信息。查看工具前已经获得的内容，才能区分重新查证与已足够时重复读取。花店的其它英文路径只保证可检索。W 开头的编号来自收录顺序，不能用有无正文倒推厂商没有功能。

## 版本与复跑边界

- [首批开测提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/e3f277beca9e48e26eb057bfe1f7f8cde41c164e/docs/prototypes/solution-source-recheck)和[首批初判](https://github.com/Lil-BobCN/enterprise-ai-discovery/blob/9c70022607d1c722c7bdece7e280c22cfbe32459/docs/prototypes/solution-source-recheck/blind.md)分开。首批脚本调用方没有自动暂停，保留故障原貌，不建议重投这批。
- [另批开测提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/tree/d55fd896ea2cb103096979579226d649ddc85f7a/docs/prototypes/solution-source-recheck)锁定 [repeat-plan.md](repeat-plan.md) 和 [repeat/seal.json](repeat/seal.json)。如另做新证据，在独立副本检出该提交，用与仓库 [run.py](../../advisor-review/run.py) 相同的已授权本机入口运行 python3 -B repeat.py run，随后运行 python3 -B repeat.py mask。会消耗模型额度。不要覆盖本批或给受测会话展示已有回答、引用表、判断规则和未来更正。结果带随机性。
- [build.py](build.py)只用于解释如何由上轮提交及英文站点地图整理输入。复核使用已封存的材料，不要拿后来更新的在线资料重建覆盖。目录和题面在本次运行期间固定。
