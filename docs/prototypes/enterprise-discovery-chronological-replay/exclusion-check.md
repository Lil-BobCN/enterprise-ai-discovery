# 分时回放排除核查记录

仅供回放主持方和评估者查重。本文含候选身份和归纳材料定位，不放入老板试用包，不交给受测者。本文不含候选项目情节或结局。

## 结论与本轮选择边界

- **RedfinNow、Redfin、雷德芬未见登记。** 结论限于本文列明的评论、固定文件和提交快照，仅支持本轮内部回放的排除核查。不证明项目从未被其他会话接触，不声称模型未预训练接触。原件独立性仍待核验。
- **Zillow Offers 明确排除。** 议题 #23 第 6 条评论与固定排除清单 L589 均登记接触。`Zillow` 与 `Zillow Offers` 出现在同条记录中。`齐洛` 未命中字面记录，若指上述企业项目，沿用排除决定；中文译名映射本轮未独立验证。
- 主模型已选择 RedfinNow。按主模型给出的选择依据，在已登记排除范围内，将其作为不同企业项目处理。同类房屋买卖不等于同项目。这项选择不构成原件独立性已通过的结论，之后由主模型检查原件是否独立。
- 对 Zillow 只查接触标识，未作新候选检索。对两组候选均未外搜。候选命中只显示名称、来源定位与行号，未展开项目情节或结局。

## 核对时间与方法

本次落盘前复核时间为 `2026-12-17T17:07:07+08:00`，时区为 Asia/Shanghai。下列评论、文件和快照结果均在本次复核中重新取得。此前只读汇报未保存精确执行时间，此处不追填旧时间。

通过 `gh issue view 23 --json body,comments` 读取议题，并以 `gh api --paginate --slurp repos/Lil-BobCN/enterprise-ai-discovery/issues/23/comments?per_page=100` 核对评论全集。分页结果为 1 页、17 条。最新补报创建于 `2026-12-17T06:51:24Z`，即北京时间 2026-12-17 14:51:24。创建时间只表示补报时间，不倒推首次接触日。

固定排除清单共 690 行，扫描全文。随后扫描清单和这 17 条评论直接链接的 31 个固定文件。按 GitHub `blob/提交/路径` 链接提取并去重，未递归穷尽所有间接引用。检索大小写不敏感的名称、空格和连字符变体及部分中文异写。

```text
red[\s_-]*fin(?:[\s_-]*now)?|雷德[芬菲]|红鳍|紅鰭|zillow(?:[\s_-]*offers)?|齐洛|齊洛|兹洛|茲洛
```

扫描读取完整文本，候选命中只输出名称与行号，不输出所在行全文。名称未命中不能代替业务事件、接触史和原件独立性核验。

## 命中证据

| 材料 | 固定位置或评论 | 结果 |
|---|---|---|
| #23 第 6 条评论 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7708765391 ，正文 L8 | 命中 `Zillow Offers`，属于已接触增量补报 |
| 固定排除清单 | `8dc67135c6c3e44f45ea3808ae063cbb892c359b:docs/research/derivation-exclusions.md` L589 | 同条命中 `Zillow Offers`、`Zillow`、`Zillow-Offers` |
| 对应固定研究稿 | `6c60940786e3ddef39d40a48ff120f60b13fc7c2:docs/research/advisor-handover.md` L108、L110、L216 | 依次命中 `Zillow`、`Zillow Offers`、`Zillow-Offers` |
| Redfin 相关名称 | 本文列明的全部扫描范围 | `RedfinNow`、`Redfin`、`雷德芬`及所列异写未命中 |

固定排除清单 SHA-256 为 `e049f9789c12f8b896932807c437663d70a8d33ad56c8720b4979f28284c354d`。这份排除表须与后续补报合并使用，缺席不构成未读证明。

## 评论快照

正文 SHA-256 按 API 返回的 `body` 字符串原样 UTF-8 编码计算，不增删末尾换行。时间保留 API 的 UTC 原值。行号仅在该正文版本下有效。评论可被编辑，复验须核对正文指纹和更新时间。

| 序号 | 评论 URL | 创建时间 UTC | 更新时间 UTC | 正文 SHA-256 | 名称命中 |
|---|---|---|---|---|---|

| 1 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7703151388 | 2026-12-14T14:54:53Z | 2026-12-14T14:54:53Z | `5a71fd2a8aba149e1aacc4cd16e31c929d1e2b7cb60b9a75a396c080c97a3be3` | 未命中 |
| 2 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7707858143 | 2026-12-14T17:27:37Z | 2026-12-14T17:27:37Z | `0cbc3e6724656ea562cd4689008541de7fb69511af84136dfdf5646f9c1b4247` | 未命中 |
| 3 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7708047149 | 2026-12-14T17:34:11Z | 2026-12-14T17:34:11Z | `73dd229f594ab35039c37ca0ddc9a7bbca1be116ebd4125e18eae0bb2c862720` | 未命中 |
| 4 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7708132520 | 2026-12-14T17:37:08Z | 2026-12-14T17:37:08Z | `2eea835acfc981ecc6bd18791da36999d643b92b3c573bd4737499d89fd19ce2` | 未命中 |
| 5 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7708627110 | 2026-12-14T17:54:40Z | 2026-12-14T17:54:40Z | `cb797fdedbea873031815cbf0f05f3faa64a29721f31b15170fcda501e79dca7` | 未命中 |
| 6 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7708765391 | 2026-12-14T17:59:33Z | 2026-12-14T17:59:33Z | `3d8aaac6808dad56564381e5c251a2d8e2f78a6267865c856550490ac00cf2e2` | L8 Zillow Offers |
| 7 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7709769949 | 2026-12-14T18:34:42Z | 2026-12-14T18:34:42Z | `a4f086928c0151165fc50d658f2e9b801c5750acdba14b185ac7d66d9f7bd120` | 未命中 |
| 8 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7711981891 | 2026-12-14T19:55:33Z | 2026-12-14T19:55:33Z | `9f67cac75e905603718382301821858942ec1f01cd3975cbf19068b5f25e3299` | 未命中 |
| 9 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7714134588 | 2026-12-14T21:15:20Z | 2026-12-14T21:15:20Z | `1df2e4df270e74f753461570cbaa7f7ff08e2666a32fa8e81091f4df35a12f95` | 未命中 |
| 10 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7714693682 | 2026-12-14T21:36:34Z | 2026-12-14T21:36:34Z | `e7c58b0937e572bd58f0b2493a2e59d073cb83ef94273fc0271d8cef4cf12771` | 未命中 |
| 11 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7716831679 | 2026-12-14T23:02:34Z | 2026-12-14T23:02:34Z | `7644ae7e45056926c6c208994b4417d2e1e3e8df467b02782dcbef4af2ac40f6` | 未命中 |
| 12 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7716860380 | 2026-12-14T23:03:49Z | 2026-12-14T23:03:49Z | `6d8a61a84bc482c2418d39a3eae4438c52ecd147af0a9ba8f11aef499f4bba24` | 未命中 |
| 13 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7724048193 | 2026-12-15T04:57:00Z | 2026-12-15T04:57:00Z | `ccb81c9ea17c2aa3594086a23759fcb4dede7f1f42a5b31cf032fcc1d0d1753b` | 未命中 |
| 14 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7751969730 | 2026-12-15T22:29:18Z | 2026-12-15T22:29:18Z | `0ed05cf151afb026271d39198a5b121fddf1463a054a84a68cdda48971a3ccd9` | 未命中 |
| 15 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7782633507 | 2026-12-16T19:14:19Z | 2026-12-16T19:14:19Z | `588ed823fea3cf343ef1b30b1edb2d771e03737a1a4a51587d43f4b56c460ec9` | 未命中 |
| 16 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7789739432 | 2026-12-16T23:53:44Z | 2026-12-16T23:53:44Z | `f31d23d00dab115355e99e721476812ba1a866713873702e0d4175050035440a` | 未命中 |
| 17 | https://github.com/Lil-BobCN/enterprise-ai-discovery/issues/23#issuecomment-7797825333 | 2026-12-17T06:51:24Z | 2026-12-17T06:51:24Z | `9e42e797248fb4d34708f8101725cbd7c2369b6c404de15e7bbccf1a5710f96e` | 未命中 |

## 固定文件核查

共 31 个直接链接的固定文件，全部可从本地 Git 对象读取。提交缩写已展开，SHA-256 按文件原始字节计算。第 9 项原评论 URL 使用 `3bb2f47bae8461deb8d2b0121323e3c4b`，本地解析到下表完整提交，未修改原评论。

| 序号 | 固定提交 | 仓库路径 | 文件 SHA-256 | 名称命中 |
|---|---|---|---|---|

| 1 | `189d355306820843cf1e060dec258e02b7bdbac7` | `docs/research/advisor-window.md` | `06900114c1b87558764247b9b6e953d19655bc74275918481a97a34ac2a327cc` | 未命中 |
| 2 | `1b4c8cfe24f463ba13773131d2d86553133a3984` | `docs/prototypes/enterprise-discovery-rc3-review/README.md` | `5b47fdaa454b6285958680ae40256a6dde46fb1290baedbc14cba8e8140fdd7b` | 未命中 |
| 3 | `1b4c8cfe24f463ba13773131d2d86553133a3984` | `docs/prototypes/enterprise-discovery-rc3-review/original/sessions.json` | `77d980c154eaddd8e461b5d221a78df313968210a20c538aa11aa86450e471fd` | 未命中 |
| 4 | `1b4c8cfe24f463ba13773131d2d86553133a3984` | `docs/prototypes/enterprise-discovery-rc3-review/supplement/protocol.json` | `84d99bf353216778ec5ba7422b5ca526e0e2860db26cc79942d7f5a36da62c81` | 未命中 |
| 5 | `1b4c8cfe24f463ba13773131d2d86553133a3984` | `docs/prototypes/enterprise-discovery-rc3-review/supplement/sessions.json` | `a42cab8ee9ed1c9a1a2bf99cceb003e286cb5b21e0f3e71b92aeed85c7293503` | 未命中 |
| 6 | `282bde0bda59d004d810d0d776785bc29f9adb56` | `docs/research/advisor-segment.md` | `15ac3ba04e6f394750d6a045a9e530cc73c69eceb8b080b3163d8f4a1b710da4` | 未命中 |
| 7 | `2b9cfac9823abba06fc3de6ee5079144c1637113` | `docs/research/advisor-trees.md` | `7b2b8cec3fcd07e04dc89385ffbdb99ae1297f80fbbdfebf2737a268ab7c25f7` | 未命中 |
| 8 | `2cc5ad54d80a3e5c7705b94d48f29e6ceeada92e` | `docs/research/advisor-priority.md` | `f8f5286e9e3fda0307c09ae2d6e2c29286d95d088e987d75ec2773d142c11353` | 未命中 |
| 9 | `3bb2f47bae8461deb8d2b0121323e3c4bce16a5b` | `docs/prototypes/advisor-entry/observations/transcripts.md` | `d792a7da4de5ade0caa010bff49cbc5cda09f02cc77d802ca5a0767177986d90` | 未命中 |
| 10 | `3bb2f47bae8461deb8d2b0121323e3c4bce16a5b` | `docs/prototypes/advisor-entry.md` | `94f756d5a02af7e09a2739e83c4ba5b098cf04a2d6a174b5115770e7fbb9bb8b` | 未命中 |
| 11 | `3bb2f47bae8461deb8d2b0121323e3c4bce16a5b` | `docs/prototypes/advisor-entry/observations/versions.json` | `53dffe16338b0d2f8b0708c85b138bddaaf49679e8358b9cca57c72767557711` | 未命中 |
| 12 | `5781d57d63bd9db96af55c65e0f1183e50bfd79c` | `docs/prototypes/advisor-allocation-all-runs.json` | `03b33bfb442de5ca08a15e9e89eb9c5078a2d1531c5c56bd8ee4385f05895582` | 未命中 |
| 13 | `5781d57d63bd9db96af55c65e0f1183e50bfd79c` | `docs/prototypes/advisor-allocation.md` | `9774cf0a0443a651f0f5304f446ccbad20435c50cc75cd3a51abe10f194979b6` | 未命中 |
| 14 | `595dac0289644d59cd907c81067bb5258efcbcd2` | `docs/research/advisor-role.md` | `e0796732435b6574afa10a2c15a186cd7e40425461d61b4e4cfab194a4d40473` | 未命中 |
| 15 | `59af1e22a82a6d10d349185287caf4dfe3ba9262` | `docs/research/advisor-challenge.md` | `f7926a76ed558492193e702c5dddc76c190024fd95922fa5548914c73375f0d4` | 未命中 |
| 16 | `6a3d3ed3f4005088fc32da5141c322af159b829a` | `docs/prototypes/advisor-create.md` | `f078c06d32c3a9c922f3802fbccd5a9986f2f54d2565df8fe46a2e2d255a650d` | 未命中 |
| 17 | `6a3d3ed3f4005088fc32da5141c322af159b829a` | `docs/prototypes/advisor-create/freeze.py` | `f3ee14e8032b991f7f7632f9b6b8402bfcdecddaeee729e6d2ab18476f314960` | 未命中 |
| 18 | `6c60940786e3ddef39d40a48ff120f60b13fc7c2` | `docs/research/advisor-handover.md` | `30b306952e6affbb0f591aed49d655176a0fd8cf1031f8e281ccc9e54b33da37` | L108 Zillow；L110 Zillow Offers；L216 Zillow-Offers |
| 19 | `71f1338c1bf1e5812cf308e21ac37ed42bc250cc` | `docs/prototypes/advisor-deadline.md` | `641e2240cadf5d3c0d8a744e6fb221b85d218ec1d1ecf8a8dc41b41d28e27a48` | 未命中 |
| 20 | `752716a40a4686badceb60525ff6ea861ec71110` | `docs/research/fde-wayfinder-independent-review.md` | `1301245d54b89f3d4ed78366ad466c8b95e8dbd2b54d432884894cb6f9b35dcb` | 未命中 |
| 21 | `8199290aaf83109f66cdb27640557104ae771cda` | `docs/research/advisor-options.md` | `15ccafaddee08907ad0e8827531f369e39461db9acc824f0c63470018e6b872f` | 未命中 |
| 22 | `8dc67135c6c3e44f45ea3808ae063cbb892c359b` | `docs/research/derivation-exclusions.md` | `e049f9789c12f8b896932807c437663d70a8d33ad56c8720b4979f28284c354d` | L589 Zillow, Zillow Offers, Zillow-Offers |
| 23 | `b4efdc61249e950671cb17680ed3e2a49d707604` | `docs/prototypes/advisor-authority/v2/results.md` | `2b5e7e939f43df485e7d7855b6b318fc34845e02e0fd60f2d916453562f116d6` | 未命中 |
| 24 | `c7cc702a21cd211a62a6e1c4bbdbffc0f1798ca3` | `docs/research/advisor-unseen.md` | `81748574eadab0b53362075646d9e29561add53b6a76b1ba959b941d4862b763` | 未命中 |
| 25 | `ce13a599ac8be9c33244d537127f3569aa1e91bd` | `docs/research/advisor-strength.md` | `d0566888fc114e744cbc064116a846a62f2b2b7840b78e1cbba1cfe3a5a401bb` | 未命中 |
| 26 | `d44e73500fc2bcc8c8e8ed583b442d1e98e6d342` | `docs/research/advisor-practice.md` | `e33743f6253ddb8c9c2c2fb6e538185e7e3ac38622acc770c9a6509c1bd5ae52` | 未命中 |
| 27 | `de70dc4148ce7693761062498aa91a282b736786` | `docs/research/advisor-client.md` | `1d0d370ad699d0d59cc8f26385c21e55fbe17c96210f71cb0c8e235aefe3c630` | 未命中 |
| 28 | `ee084aeed54973ea37c510fb193743125d81e704` | `docs/prototypes/advisor-diagnose.md` | `c25a27692f8aa987196675b56760f4fefc6998539494e828e8fe46b83c319711` | 未命中 |
| 29 | `ee084aeed54973ea37c510fb193743125d81e704` | `docs/prototypes/advisor-diagnose/third/results.md` | `3e9c2d050c9acc933c9cef0bbbdd8e968c9150a687da3f978d3a31502da04541` | 未命中 |
| 30 | `f2246473c3172fc614385b9413001caf9310a010` | `docs/research/advisor-value.md` | `9acd76dc1f7bbfbf0e33a83e6a0169e82bd05cbf2e59de96588a6d5582981666` | 未命中 |
| 31 | `fcd9c2789a84c2a99061bcdc564a160053cbfb66` | `docs/prototypes/advisor-authority.md` | `ab0c8ef31cc0d97fa8b1da6cb46fbe0b228bae51ab3ed83022958d865adedfb5` | 未命中 |

## 提交快照交叉核查

按 `git ls-tree -r` 枚举文件，逐个读取，跳过含 NUL 字节或无法按 UTF-8 解码的文件，扫描其余文本全文。范围限于固定提交中的已跟踪文件，不含本轮新记录和其他未跟踪工作。

| 固定提交 | 文件总数 | 扫描 UTF-8 文本数 | 名称命中 |
|---|---|---|---|

| `3061201303d0f8b073af05019cf3168cd7e6939c` | 52 | 33 | 未命中 |
| `1b4c8cfe24f463ba13773131d2d86553133a3984` | 68 | 49 | 未命中 |

两个快照均未命中，但其他固定研究分支和议题评论已登记 Zillow。只检查当前 HEAD 或 RC3 交接提交，会漏掉这项排除依据。

## 盲区与后续核验

1. 名称检索覆盖已声明范围，未穷尽其他译名、匿名项目、未登记别名和业务事件特征。未证明全部参与者的接触史完整。
2. 31 个文件来自清单及 17 条评论的直接固定链接。未递归扫描所有间接引用、其他分支全部历史、其他议题全部评论、私有会话、二进制附件或未补报材料。固定文件可读取不证明其外部原件独立或可信。
3. 本轮没有外搜候选、检查外部原件、判断项目结果或执行回放。RedfinNow 与既有排除项目的材料主体、事件链、同源报道和原件独立性仍由主模型核验。新增接触须登记，回放前须复查。
4. 本核查仅支持本轮内部回放准备。无法据此排除模型预训练接触，也不能替代独立专家评阅、目标应用增量或真实经营效果验证。识别项目、提前获知后续事实或无法隔离时，保留污染和缺口，不计干净通过。

## 只读复验

在仓库根目录执行下列命令。脚本仅读本文、Git 对象和 GitHub 议题评论，计算在内存中完成。不会写文件、拉取分支、提交、推送或发布评论，也不访问候选外部资料。需已安装 `gh` 且能读取本仓库议题，固定提交须在本地可取。

脚本核对全部评论的 URL、创建时间、更新时间、正文指纹和新增评论，复验 31 个文件及两个快照，重新提取直接链接集合。后续评论增加或原评论编辑会使复验失败，应追加核查并保留本次快照。输出只含定位、名称及校验状态，不输出候选情节或结局。


```sh
python3 - <<'PYVERIFY'
from pathlib import Path
from urllib.parse import unquote
import hashlib
import json
import re
import subprocess

path = Path('docs/prototypes/enterprise-discovery-chronological-replay/exclusion-check.md')
doc = path.read_text(encoding='utf-8')
pattern = r'red[\s_-]*fin(?:[\s_-]*now)?|雷德[芬菲]|红鳍|紅鰭|zillow(?:[\s_-]*offers)?|齐洛|齊洛|兹洛|茲洛'
rx = re.compile(pattern, re.I)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git(spec):
    return subprocess.check_output(['git', 'show', spec])

def rows(heading):
    section = doc.split('## ' + heading + '\n', 1)[1].split('\n## ', 1)[0]
    result = []
    for line in section.splitlines():
        if not line.startswith('| '):
            continue
        values = [cell.strip().strip('`') for cell in line.strip('|').split('|')]
        if values[0].isdigit():
            result.append(values)
    return result

def matches(text):
    return [(i, sorted(set(m.group() for m in rx.finditer(line))))
            for i, line in enumerate(text.splitlines(), 1) if rx.search(line)]

pages = json.loads(subprocess.check_output([
    'gh', 'api', '--paginate', '--slurp',
    'repos/Lil-BobCN/enterprise-ai-discovery/issues/23/comments?per_page=100'
]))
comments = [comment for page in pages for comment in page]
by_url = {comment['html_url']: comment for comment in comments}
expected_comments = rows('评论快照')
assert len(expected_comments) == 17
assert set(by_url) == {row[1] for row in expected_comments}, '评论集合已变化'
for row in expected_comments:
    _, url, created, updated, fingerprint, _ = row
    comment = by_url[url]
    assert (comment['created_at'], comment['updated_at']) == (created, updated), url
    assert sha(comment['body'].encode('utf-8')) == fingerprint, url
    print('COMMENT', url, matches(comment['body']))

expected_files = rows('固定文件核查')
assert len(expected_files) == 31
for _, revision, filename, fingerprint, _ in expected_files:
    data = git(revision + ':' + filename)
    assert sha(data) == fingerprint, (revision, filename)
    print('FILE', revision + ':' + filename, matches(data.decode('utf-8')))

exclusion = git('8dc67135c6c3e44f45ea3808ae063cbb892c359b:docs/research/derivation-exclusions.md')
assert len(exclusion.decode('utf-8').splitlines()) == 690
link_pattern = r'https://github\.com/Lil-BobCN/enterprise-ai-discovery/blob/([0-9a-f]{7,40})/([^\s)#]+)'
linked = set()
for text in [exclusion.decode('utf-8')] + [c['body'] for c in comments]:
    for revision, filename in re.findall(link_pattern, text):
        full = subprocess.check_output([
            'git', 'rev-parse', revision + '^{commit}'
        ], text=True).strip()
        linked.add((full, unquote(filename)))
assert linked == {(row[1], row[2]) for row in expected_files}, '直接固定链接范围已变化'

for revision, expected_total, expected_text in [
    ('3061201303d0f8b073af05019cf3168cd7e6939c', 52, 33),
    ('1b4c8cfe24f463ba13773131d2d86553133a3984', 68, 49),
]:
    paths = [p for p in subprocess.check_output([
        'git', 'ls-tree', '-r', '--name-only', '-z', revision
    ]).decode('utf-8').split('\0') if p]
    assert len(paths) == expected_total
    text_count = 0
    for filename in paths:
        data = git(revision + ':' + filename)
        if b'\0' in data:
            continue
        try:
            text = data.decode('utf-8')
        except UnicodeDecodeError:
            continue
        text_count += 1
        assert not matches(text), (revision, filename)
    assert text_count == expected_text
    print('SNAPSHOT', revision, len(paths), text_count, 'NO MATCH')
print('PASS', len(expected_comments), 'comments', len(expected_files), 'fixed files')
PYVERIFY
```


## 本次记录的验证状态

验证完成于 `2026-12-17T17:08:25+08:00`。

- 已实际执行本文内嵌的只读复验脚本，结果为 `PASS 17 comments 31 fixed files`。两个提交快照的文件数、文本数和名称未命中结果一致。
- 已执行 `git diff --no-index --check -- /dev/null docs/prototypes/enterprise-discovery-chronological-replay/exclusion-check.md`，返回码为 1，检查输出为空。另逐行确认无行尾空格或制表符。
- 已执行 `git diff --stat`，已跟踪文件无修改。本次写操作仅创建并更新本文。同目录其他未跟踪文件由并行工作保留，未读取其内容，也未修改。
- 未执行 Git 提交或推送，未修改原排除清单、受测包或 GitHub 议题。
