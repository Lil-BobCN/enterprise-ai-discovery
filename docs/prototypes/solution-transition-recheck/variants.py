"""从试用包全文重建上轮原型及三处累加改动。"""
import zipfile, hashlib
from pathlib import Path
D = Path(__file__).resolve().parent
ROOT = D.parents[2]
ZIP = ROOT / 'trial/企业经营问题顾问-信息条件版.zip'
BASE = zipfile.ZipFile(ZIP).read('enterprise-discovery/SKILL.md').decode()
assert BASE.encode() == (ROOT / 'skills/enterprise-discovery/SKILL.md').read_bytes()

def before(body, anchor, addition):
    assert body.count(anchor) == 1
    return body.replace(anchor, addition + anchor)

A = before(BASE, '## 先看什么事实会让老板换一个做法', (D/'transition.md').read_text().strip()+'\n\n')
assert hashlib.sha256(A.encode()).hexdigest() == '860677bc58324962fdc5f4748439f7ca4068bb3aad6f796cfe99141377f536eb'
B = before(A, '看谁认可了什么。', '先辨清现在是谁在说话，换人后沿用最近明确的身份，区分本人和转述。简答接着上一问理解，身份已清楚就别再问。')
C = before(B, '看谁认可了什么。', '只有老板本人认可当前整份问题概述并愿意继续，才能开始或恢复制定方案。员工即使全认、要求继续，或转来无法核实的同意，也只采纳他经手的事实，交回老板判断，到此停住。局部认可不推翻已核事实。')
DRAFT = before(C, '如果老板已经明确要一份表', '草稿也只能写到本轮能走的地方。')
DRAFT = before(DRAFT, '先查老板偏好的办法为什么可能有效', '本节只在老板已认可当前判断并要继续时使用。等老板核对期间，整份答复连备选方向、选型问题和附带建议都不列。\n\n')
DRAFT = before(DRAFT, '老板只在比较方案时', '转述只写本轮已确定的事。指出依据不够时不代作审批，指定岗位不能代替本次批准。\n\n')
VERSIONS = dict(A=A, B=B, C=C, D=DRAFT)
