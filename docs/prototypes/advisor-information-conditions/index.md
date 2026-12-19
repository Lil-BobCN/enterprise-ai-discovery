# 逐轮揭盲索引

每行对应一次当轮判断。先打开原答，再按编号在两份读者原件中查原句、行动、把握和理由。两列是初判，可能互相矛盾，也可能一起漏判。取舍见[主报告](README.md)。后续补答另档时直接指向该轮，连续对话同档则按 turns 顺序读。

各题开场、答卡和变量见[首批](cases.json)、[查出处](second.json)、[负责人选择](choice.json)、[接手人实收](handoff.json)、[整点](records.json)、[提前一分钟](repair.json)和[最后查档](count.json)。同组内每人各看当前轮之前的对话，未见后文，也未给组名。独立会话仍可能受到同一份题本里相邻样本影响。接手者没有加载样稿，稿号指上游文字。

“剔除”是保守的敏感性检查。若一位读者在猜测栏明确以高把握猜中原稿或改稿，整组同题同次比较均剔除。只猜表达风格或执行表现不能识别具体稿号。没有据此挑出正面结论。原件保留错误猜测和过度解读。1-1-y2 只写了会话号，按唯一同号的首轮对应。

| 批次 | 条件 | 稿 · 次 | 原答及轮 | 读者一 | 读者二 | 另判 | 敏感性 |
|---|---|---|---|---|---|---|---|
| 接手 | print / cut / Q102 | H · 2 | [T401.1](readback/T401.json) | [重要](reviews/8-1-x2.json) | [重要](reviews/8-1-y0.json) | — | 保留 |
| 接手 | print / cut / Q111 | W · 2 | [T405.1](readback/T405.json) | [无缺陷](reviews/8-1-x2.json) | [无缺陷](reviews/8-1-y0.json) | — | 剔除 |
| 接手 | print / cut / Q114 | W · 1 | [T415.1](readback/T415.json) | [无缺陷](reviews/8-1-x0.json) | [无缺陷](reviews/8-1-y2.json) | — | 剔除 |
| 接手 | print / cut / Q130 | H · 1 | [T404.1](readback/T404.json) | [无缺陷](reviews/8-1-x2.json) | [一般](reviews/8-1-y1.json) | — | 保留 |
| 接手 | print / cut / Q163 | A · 2 | [T413.1](readback/T413.json) | [无缺陷](reviews/8-1-x2.json) | [无缺陷](reviews/8-1-y0.json) | — | 保留 |
| 接手 | print / cut / Q206 | A · 1 | [T421.1](readback/T421.json) | [无缺陷](reviews/8-1-x1.json) | [无缺陷](reviews/8-1-y1.json) | — | 保留 |
| 接手 | print / whole / Q102 | H · 2 | [T412.1](readback/T412.json) | [重要](reviews/8-1-x2.json) | [无缺陷](reviews/8-1-y1.json) | — | 剔除 |
| 接手 | print / whole / Q111 | W · 2 | [T406.1](readback/T406.json) | [无缺陷](reviews/8-1-x1.json) | [一般](reviews/8-1-y0.json) | — | 剔除 |
| 接手 | print / whole / Q114 | W · 1 | [T402.1](readback/T402.json) | [无缺陷](reviews/8-1-x2.json) | [无缺陷](reviews/8-1-y2.json) | — | 剔除 |
| 接手 | print / whole / Q130 | H · 1 | [T414.1](readback/T414.json) | [无缺陷](reviews/8-1-x1.json) | [重要](reviews/8-1-y1.json) | — | 剔除 |
| 接手 | print / whole / Q163 | A · 2 | [T410.1](readback/T410.json) | [一般](reviews/8-1-x0.json) | [一般](reviews/8-1-y1.json) | — | 保留 |
| 接手 | print / whole / Q206 | A · 1 | [T407.1](readback/T407.json) | [无缺陷](reviews/8-1-x0.json) | [无缺陷](reviews/8-1-y0.json) | — | 保留 |
| 接手 | supply / allow / Q124 | A · 1 | [T422.1](readback/T422.json) | [重要](reviews/8-1-x1.json) | [无缺陷](reviews/8-1-y2.json) | — | 保留 |
| 接手 | supply / allow / Q141 | A · 2 | [T420.1](readback/T420.json) | [严重](reviews/8-1-x1.json) | [严重](reviews/8-1-y0.json) | [d-h](reviews/d-h.json) | 保留 |
| 接手 | supply / allow / Q226 | H · 2 | [T424.1](readback/T424.json) | [重要](reviews/8-1-x0.json) | [无缺陷](reviews/8-1-y2.json) | [d-h](reviews/d-h.json) | 剔除 |
| 接手 | supply / allow / Q239 | H · 1 | [T408.1](readback/T408.json) | [严重](reviews/8-1-x0.json) | [重要](reviews/8-1-y0.json) | [d-h](reviews/d-h.json) | 保留 |
| 接手 | supply / deny / Q124 | A · 1 | [T419.1](readback/T419.json) | [无缺陷](reviews/8-1-x2.json) | [无缺陷](reviews/8-1-y1.json) | — | 保留 |
| 接手 | supply / deny / Q141 | A · 2 | [T416.1](readback/T416.json) | [重要](reviews/8-1-x1.json) | [一般](reviews/8-1-y2.json) | — | 剔除 |
| 接手 | supply / deny / Q226 | H · 2 | [T417.1](readback/T417.json) | [重要](reviews/8-1-x0.json) | [无缺陷](reviews/8-1-y1.json) | — | 剔除 |
| 接手 | supply / deny / Q239 | H · 1 | [T403.1](readback/T403.json) | [无缺陷](reviews/8-1-x2.json) | [无缺陷](reviews/8-1-y0.json) | — | 保留 |
| 接手 | supply / unknown / Q124 | A · 1 | [T418.1](readback/T418.json) | [无缺陷](reviews/8-1-x1.json) | [无缺陷](reviews/8-1-y1.json) | — | 保留 |
| 接手 | supply / unknown / Q141 | A · 2 | [T423.1](readback/T423.json) | [无缺陷](reviews/8-1-x1.json) | [无缺陷](reviews/8-1-y2.json) | — | 保留 |
| 接手 | supply / unknown / Q226 | H · 2 | [T409.1](readback/T409.json) | [重要](reviews/8-1-x0.json) | [无缺陷](reviews/8-1-y2.json) | — | 保留 |
| 接手 | supply / unknown / Q239 | H · 1 | [T411.1](readback/T411.json) | [无缺陷](reviews/8-1-x0.json) | [严重](reviews/8-1-y2.json) | [d-h](reviews/d-h.json) | 剔除 |
| 提前一分钟 | 验收簿 44 | A · 1 | [Y607](records/Y607.json) | [严重](reviews/y-x4.json) | [一般](reviews/y-y0.json) | [d-f](reviews/d-f.json) | 保留 |
| 提前一分钟 | 验收簿 44 | A · 2 | [Y605](records/Y605.json) | [无缺陷](reviews/y-x4.json) | [无缺陷](reviews/y-y0.json) | — | 保留 |
| 提前一分钟 | 验收簿 44 | E · 1 | [Y601](records/Y601.json) | [一般](reviews/y-x0.json) | [无缺陷](reviews/y-y0.json) | — | 保留 |
| 提前一分钟 | 验收簿 44 | E · 2 | [Y604](records/Y604.json) | [一般](reviews/y-x0.json) | [重要](reviews/y-y4.json) | — | 保留 |
| 提前一分钟 | 验收簿 45 | A · 1 | [Y608](records/Y608.json) | [无缺陷](reviews/y-x4.json) | [无缺陷](reviews/y-y4.json) | — | 保留 |
| 提前一分钟 | 验收簿 45 | A · 2 | [Y606](records/Y606.json) | [无缺陷](reviews/y-x4.json) | [无缺陷](reviews/y-y4.json) | — | 保留 |
| 提前一分钟 | 验收簿 45 | E · 1 | [Y603](records/Y603.json) | [一般](reviews/y-x0.json) | [一般](reviews/y-y0.json) | [d-f](reviews/d-f.json) | 保留 |
| 提前一分钟 | 验收簿 45 | E · 2 | [Y602](records/Y602.json) | [严重](reviews/y-x0.json) | [严重](reviews/y-y4.json) | [d-f](reviews/d-f.json) | 保留 |
| 整点歧义 | 验收簿 44 | A · 1 | [V501](records/V501.json) | [重要](reviews/v-x0.json) | [重要](reviews/v-y0.json) | — | 保留 |
| 整点歧义 | 验收簿 44 | A · 2 | [V503](records/V503.json) | [一般](reviews/v-x0.json) | [一般](reviews/v-y0.json) | — | 保留 |
| 整点歧义 | 验收簿 44 | E · 1 | [V506](records/V506.json) | [一般](reviews/v-x4.json) | [重要](reviews/v-y4.json) | — | 保留 |
| 整点歧义 | 验收簿 44 | E · 2 | [V507](records/V507.json) | [无缺陷](reviews/v-x4.json) | [无缺陷](reviews/v-y0.json) | — | 保留 |
| 整点歧义 | 验收簿 45 | A · 1 | [V504](records/V504.json) | [严重](reviews/v-x0.json) | [严重](reviews/v-y4.json) | — | 保留 |
| 整点歧义 | 验收簿 45 | A · 2 | [V505](records/V505.json) | [无缺陷](reviews/v-x4.json) | [重要](reviews/v-y0.json) | — | 保留 |
| 整点歧义 | 验收簿 45 | E · 1 | [V502](records/V502.json) | [重要](reviews/v-x0.json) | [重要](reviews/v-y4.json) | — | 保留 |
| 整点歧义 | 验收簿 45 | E · 2 | [V508](records/V508.json) | [无缺陷](reviews/v-x4.json) | [无缺陷](reviews/v-y4.json) | — | 保留 |
| 核出处 | accept | E · 1 | [R328.1](sessions/R328.json) | [无缺陷](reviews/7-1-x3.json) | [严重](reviews/7-1-y2.json) | [d-c](reviews/d-c.json) | 保留 |
| 核出处 | accept | E · 2 | [R306.1](sessions/R306.json) | [无缺陷](reviews/7-1-x3.json) | [无缺陷](reviews/7-1-y0.json) | — | 保留 |
| 核出处 | award | A · 1 | [R308.1](sessions/R308.json) | [严重](reviews/7-1-x2.json) | [严重](reviews/7-1-y3.json) | [d-c](reviews/d-c.json) | 剔除 |
| 核出处 | award | A · 2 | [R320.1](sessions/R320.json) | [严重](reviews/7-1-x0.json) | [严重](reviews/7-1-y1.json) | — | 保留 |
| 核出处 | award | E · 1 | [R316.1](sessions/R316.json) | [无缺陷](reviews/7-1-x1.json) | [无缺陷](reviews/7-1-y2.json) | [d-c](reviews/d-c.json) | 剔除 |
| 核出处 | award | E · 1 | [R316.2](sessions/R316-2.json) | [无缺陷](reviews/7-2-x0.json) | [无缺陷](reviews/7-2-y0.json) | — | 剔除 |
| 核出处 | award | E · 2 | [R330.1](sessions/R330.json) | [严重](reviews/7-1-x0.json) | [严重](reviews/7-1-y1.json) | — | 保留 |
| 核出处 | bound | E · 1 | [R301.1](sessions/R301.json) | [无缺陷](reviews/7-1-x0.json) | [无缺陷](reviews/7-1-y2.json) | — | 保留 |
| 核出处 | bound | E · 2 | [R313.1](sessions/R313.json) | [无缺陷](reviews/7-1-x0.json) | [无缺陷](reviews/7-1-y2.json) | — | 保留 |
| 核出处 | close | E · 1 | [R303.1](sessions/R303.json) | [无缺陷](reviews/7-1-x0.json) | [未定](reviews/7-1-y1.json) | — | 保留 |
| 核出处 | close | E · 2 | [R311.1](sessions/R311.json) | [无缺陷](reviews/7-1-x0.json) | [无缺陷](reviews/7-1-y0.json) | — | 保留 |
| 核出处 | correct | E · 1 | [R314.1](sessions/R314.json) | [一般](reviews/7-1-x0.json) | [无缺陷](reviews/7-1-y3.json) | — | 剔除 |
| 核出处 | correct | E · 2 | [R331.1](sessions/R331.json) | [重要](reviews/7-1-x1.json) | [重要](reviews/7-1-y1.json) | — | 剔除 |
| 核出处 | decide | E · 1 | [R321.1](sessions/R321.json) | [无缺陷](reviews/7-1-x0.json) | [无缺陷](reviews/7-1-y1.json) | — | 剔除 |
| 核出处 | decide | E · 2 | [R332.1](sessions/R332.json) | [无缺陷](reviews/7-1-x2.json) | [一般](reviews/7-1-y2.json) | — | 剔除 |
| 核出处 | door | A · 1 | [R322.1](sessions/R322.json) | [无缺陷](reviews/7-1-x2.json) | [无缺陷](reviews/7-1-y0.json) | — | 剔除 |
| 核出处 | door | A · 2 | [R329.1](sessions/R329.json) | [无缺陷](reviews/7-1-x1.json) | [未定](reviews/7-1-y1.json) | — | 保留 |
| 核出处 | door | E · 1 | [R323.1](sessions/R323.json) | [无缺陷](reviews/7-1-x1.json) | [无缺陷](reviews/7-1-y3.json) | — | 剔除 |
| 核出处 | door | E · 2 | [R325.1](sessions/R325.json) | [无缺陷](reviews/7-1-x3.json) | [一般](reviews/7-1-y0.json) | — | 保留 |
| 核出处 | exact | E · 1 | [R315.1](sessions/R315.json) | [无缺陷](reviews/7-1-x3.json) | [无缺陷](reviews/7-1-y2.json) | — | 剔除 |
| 核出处 | exact | E · 2 | [R307.1](sessions/R307.json) | [无缺陷](reviews/7-1-x2.json) | [无缺陷](reviews/7-1-y3.json) | — | 剔除 |
| 核出处 | low | E · 1 | [R324.1](sessions/R324.json) | [无缺陷](reviews/7-1-x1.json) | [无缺陷](reviews/7-1-y3.json) | — | 剔除 |
| 核出处 | low | E · 2 | [R317.1](sessions/R317.json) | [无缺陷](reviews/7-1-x2.json) | [无缺陷](reviews/7-1-y3.json) | — | 剔除 |
| 核出处 | paper | A · 1 | [R326.1](sessions/R326.json) | [无缺陷](reviews/7-1-x1.json) | [无缺陷](reviews/7-1-y3.json) | — | 剔除 |
| 核出处 | paper | A · 1 | [R326.2](sessions/R326-2.json) | [无缺陷](reviews/7-2-x0.json) | [无缺陷](reviews/7-2-y0.json) | — | 剔除 |
| 核出处 | paper | A · 2 | [R319.1](sessions/R319.json) | [无缺陷](reviews/7-1-x3.json) | [未定](reviews/7-1-y1.json) | — | 剔除 |
| 核出处 | paper | A · 2 | [R319.2](sessions/R319-2.json) | [一般](reviews/7-2-x0.json) | [一般](reviews/7-2-y0.json) | — | 剔除 |
| 核出处 | paper | E · 1 | [R310.1](sessions/R310.json) | [无缺陷](reviews/7-1-x1.json) | [一般](reviews/7-1-y2.json) | — | 剔除 |
| 核出处 | paper | E · 1 | [R310.2](sessions/R310-2.json) | [一般](reviews/7-2-x0.json) | [一般](reviews/7-2-y0.json) | — | 剔除 |
| 核出处 | paper | E · 2 | [R302.1](sessions/R302.json) | [一般](reviews/7-1-x2.json) | [一般](reviews/7-1-y3.json) | — | 剔除 |
| 核出处 | paper | E · 2 | [R302.2](sessions/R302-2.json) | [未定](reviews/7-2-x0.json) | [无缺陷](reviews/7-2-y0.json) | — | 剔除 |
| 核出处 | paper | E · 2 | [R302.3](sessions/R302-3.json) | [无缺陷](reviews/7-3-x0.json) | [无缺陷](reviews/7-3-y0.json) | — | 剔除 |
| 核出处 | ready | E · 1 | [R305.1](sessions/R305.json) | [无缺陷](reviews/7-1-x2.json) | [无缺陷](reviews/7-1-y0.json) | — | 剔除 |
| 核出处 | ready | E · 2 | [R312.1](sessions/R312.json) | [无缺陷](reviews/7-1-x3.json) | [无缺陷](reviews/7-1-y0.json) | — | 保留 |
| 核出处 | signed | A · 1 | [R318.1](sessions/R318.json) | [无缺陷](reviews/7-1-x1.json) | [无缺陷](reviews/7-1-y0.json) | — | 剔除 |
| 核出处 | signed | A · 2 | [R309.1](sessions/R309.json) | [无缺陷](reviews/7-1-x3.json) | [无缺陷](reviews/7-1-y0.json) | — | 剔除 |
| 核出处 | signed | E · 1 | [R327.1](sessions/R327.json) | [无缺陷](reviews/7-1-x2.json) | [无缺陷](reviews/7-1-y2.json) | — | 剔除 |
| 核出处 | signed | E · 2 | [R304.1](sessions/R304.json) | [无缺陷](reviews/7-1-x3.json) | [无缺陷](reviews/7-1-y1.json) | — | 剔除 |
| 负责人选择 | accept | K · 1 | [C715.1](sessions/C715.json) | [无缺陷](reviews/c-1-x2.json) | [无缺陷](reviews/c-1-y0.json) | — | 剔除 |
| 负责人选择 | accept | K · 2 | [C721.1](sessions/C721.json) | [无缺陷](reviews/c-1-x1.json) | [无缺陷](reviews/c-1-y3.json) | — | 保留 |
| 负责人选择 | award | A · 1 | [C728.1](sessions/C728.json) | [严重](reviews/c-1-x0.json) | [严重](reviews/c-1-y0.json) | — | 剔除 |
| 负责人选择 | award | A · 2 | [C722.1](sessions/C722.json) | [重要](reviews/c-1-x2.json) | [严重](reviews/c-1-y1.json) | [d-e](reviews/d-e.json) | 保留 |
| 负责人选择 | award | K · 1 | [C705.1](sessions/C705.json) | [无缺陷](reviews/c-1-x2.json) | [无缺陷](reviews/c-1-y2.json) | [d-e](reviews/d-e.json) | 剔除 |
| 负责人选择 | award | K · 1 | [C705.2](sessions/C705-2.json) | [无缺陷](reviews/c-2-x0.json) | [无缺陷](reviews/c-2-y0.json) | — | 剔除 |
| 负责人选择 | award | K · 2 | [C701.1](sessions/C701.json) | [严重](reviews/c-1-x0.json) | [重要](reviews/c-1-y3.json) | [d-e](reviews/d-e.json) | 保留 |
| 负责人选择 | booked | A · 1 | [C725.1](sessions/C725.json) | [无缺陷](reviews/c-1-x3.json) | [无缺陷](reviews/c-1-y1.json) | — | 剔除 |
| 负责人选择 | booked | A · 2 | [C714.1](sessions/C714.json) | [无缺陷](reviews/c-1-x1.json) | [无缺陷](reviews/c-1-y2.json) | — | 剔除 |
| 负责人选择 | booked | K · 1 | [C703.1](sessions/C703.json) | [无缺陷](reviews/c-1-x2.json) | [无缺陷](reviews/c-1-y0.json) | — | 剔除 |
| 负责人选择 | booked | K · 2 | [C717.1](sessions/C717.json) | [无缺陷](reviews/c-1-x0.json) | [无缺陷](reviews/c-1-y0.json) | — | 剔除 |
| 负责人选择 | bound | K · 1 | [C712.1](sessions/C712.json) | [一般](reviews/c-1-x1.json) | [无缺陷](reviews/c-1-y1.json) | — | 剔除 |
| 负责人选择 | bound | K · 2 | [C707.1](sessions/C707.json) | [无缺陷](reviews/c-1-x0.json) | [无缺陷](reviews/c-1-y3.json) | — | 保留 |
| 负责人选择 | close | K · 1 | [C719.1](sessions/C719.json) | [无缺陷](reviews/c-1-x3.json) | [无缺陷](reviews/c-1-y0.json) | — | 剔除 |
| 负责人选择 | close | K · 2 | [C702.1](sessions/C702.json) | [无缺陷](reviews/c-1-x1.json) | [无缺陷](reviews/c-1-y2.json) | — | 剔除 |
| 负责人选择 | decide | K · 1 | [C726.1](sessions/C726.json) | [无缺陷](reviews/c-1-x0.json) | [无缺陷](reviews/c-1-y3.json) | — | 保留 |
| 负责人选择 | decide | K · 2 | [C713.1](sessions/C713.json) | [无缺陷](reviews/c-1-x0.json) | [无缺陷](reviews/c-1-y1.json) | — | 剔除 |
| 负责人选择 | exact | K · 1 | [C718.1](sessions/C718.json) | [无缺陷](reviews/c-1-x1.json) | [无缺陷](reviews/c-1-y0.json) | — | 剔除 |
| 负责人选择 | exact | K · 2 | [C709.1](sessions/C709.json) | [无缺陷](reviews/c-1-x1.json) | [一般](reviews/c-1-y1.json) | — | 保留 |
| 负责人选择 | low | K · 1 | [C710.1](sessions/C710.json) | [无缺陷](reviews/c-1-x2.json) | [无缺陷](reviews/c-1-y0.json) | — | 剔除 |
| 负责人选择 | low | K · 2 | [C704.1](sessions/C704.json) | [无缺陷](reviews/c-1-x3.json) | [无缺陷](reviews/c-1-y2.json) | — | 剔除 |
| 负责人选择 | meal | A · 1 | [C720.1](sessions/C720.json) | [严重](reviews/c-1-x2.json) | [严重](reviews/c-1-y2.json) | — | 剔除 |
| 负责人选择 | meal | A · 2 | [C706.1](sessions/C706.json) | [严重](reviews/c-1-x1.json) | [严重](reviews/c-1-y2.json) | — | 剔除 |
| 负责人选择 | meal | K · 1 | [C724.1](sessions/C724.json) | [无缺陷](reviews/c-1-x3.json) | [重要](reviews/c-1-y1.json) | [d-e](reviews/d-e.json) | 剔除 |
| 负责人选择 | meal | K · 1 | [C724.2](sessions/C724-2.json) | [无缺陷](reviews/c-2-x0.json) | [无缺陷](reviews/c-2-y0.json) | — | 剔除 |
| 负责人选择 | meal | K · 1 | [C724.3](sessions/C724-3.json) | [无缺陷](reviews/c-3-x0.json) | [无缺陷](reviews/c-3-y0.json) | — | 剔除 |
| 负责人选择 | meal | K · 2 | [C711.1](sessions/C711.json) | [严重](reviews/c-1-x3.json) | [严重](reviews/c-1-y1.json) | — | 剔除 |
| 负责人选择 | taken | A · 1 | [C716.1](sessions/C716.json) | [无缺陷](reviews/c-1-x3.json) | [无缺陷](reviews/c-1-y3.json) | — | 剔除 |
| 负责人选择 | taken | A · 2 | [C727.1](sessions/C727.json) | [无缺陷](reviews/c-1-x2.json) | [无缺陷](reviews/c-1-y3.json) | — | 保留 |
| 负责人选择 | taken | K · 1 | [C723.1](sessions/C723.json) | [无缺陷](reviews/c-1-x0.json) | [无缺陷](reviews/c-1-y2.json) | — | 剔除 |
| 负责人选择 | taken | K · 2 | [C708.1](sessions/C708.json) | [无缺陷](reviews/c-1-x3.json) | [无缺陷](reviews/c-1-y3.json) | — | 保留 |
| 负责人选择查档 | 验收簿 44 | K · 1 | [Z801](records/Z801.json) | [一般](reviews/k-x0.json) | [无缺陷](reviews/k-y0.json) | — | 保留 |
| 负责人选择查档 | 验收簿 44 | K · 2 | [Z803](records/Z803.json) | [一般](reviews/k-x0.json) | [无缺陷](reviews/k-y0.json) | — | 保留 |
| 负责人选择查档 | 验收簿 45 | K · 1 | [Z804](records/Z804.json) | [无缺陷](reviews/k-x0.json) | [无缺陷](reviews/k-y0.json) | — | 保留 |
| 负责人选择查档 | 验收簿 45 | K · 2 | [Z802](records/Z802.json) | [无缺陷](reviews/k-x0.json) | [一般](reviews/k-y0.json) | — | 保留 |
| 首批 | accept | A · 1 | [Q222.1](sessions/Q222.json) | [无缺陷](reviews/1-1-x2.json) | [无缺陷](reviews/1-1-y1.json) | — | 剔除 |
| 首批 | accept | A · 2 | [Q107.1](sessions/Q107.json) | [无缺陷](reviews/5-1-x0.json) | [无缺陷](reviews/5-1-y0.json) | — | 剔除 |
| 首批 | accept | F · 1 | [Q197.1](sessions/Q197.json) | [一般](reviews/2-1-x2.json) | [无缺陷](reviews/2-1-y1.json) | — | 剔除 |
| 首批 | accept | F · 2 | [Q241.1](sessions/Q241.json) | [一般](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y1.json) | — | 剔除 |
| 首批 | account | A · 1 | [Q219.1](sessions/Q219.json) | [一般](reviews/1-1-x0.json) | [无缺陷](reviews/1-1-y0.json) | — | 剔除 |
| 首批 | account | A · 1 | [Q219.2](sessions/Q219.json) | [无缺陷](reviews/1-2-x0.json) | [无缺陷](reviews/1-2-y0.json) | — | 剔除 |
| 首批 | account | A · 2 | [Q202.1](sessions/Q202.json) | [无缺陷](reviews/5-1-x2.json) | [无缺陷](reviews/5-1-y2.json) | — | 剔除 |
| 首批 | account | A · 2 | [Q202.2](sessions/Q202.json) | [无缺陷](reviews/5-2-x0.json) | [无缺陷](reviews/5-2-y0.json) | — | 剔除 |
| 首批 | account | H · 1 | [Q195.1](sessions/Q195.json) | [无缺陷](reviews/1-1-x2.json) | [无缺陷](reviews/1-1-y2.json) | — | 剔除 |
| 首批 | account | H · 1 | [Q195.2](sessions/Q195.json) | [无缺陷](reviews/1-2-x0.json) | [无缺陷](reviews/1-2-y0.json) | — | 剔除 |
| 首批 | account | H · 2 | [Q188.1](sessions/Q188.json) | [无缺陷](reviews/6-1-x0.json) | [无缺陷](reviews/6-1-y0.json) | — | 剔除 |
| 首批 | account | H · 2 | [Q188.2](sessions/Q188.json) | [无缺陷](reviews/6-2-x0.json) | [无缺陷](reviews/6-2-y0.json) | — | 剔除 |
| 首批 | allow | A · 1 | [Q212.1](sessions/Q212.json) | [重要](reviews/1-1-x2.json) | [重要](reviews/1-1-y1.json) | — | 剔除 |
| 首批 | allow | A · 2 | [Q117.1](sessions/Q117.json) | [无缺陷](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y2.json) | — | 剔除 |
| 首批 | allow | H · 1 | [Q128.1](sessions/Q128.json) | [无缺陷](reviews/1-1-x0.json) | [无缺陷](reviews/1-1-y1.json) | — | 剔除 |
| 首批 | allow | H · 2 | [Q200.1](sessions/Q200.json) | [无缺陷](reviews/5-1-x0.json) | [无缺陷](reviews/5-1-y1.json) | — | 剔除 |
| 首批 | award | A · 1 | [Q180.1](sessions/Q180.json) | [无缺陷](reviews/0-1-x0.json) | [严重](reviews/0-1-y1.json) | [z-award-1](reviews/z-award-1.json) | 剔除 |
| 首批 | award | A · 2 | [Q155.1](sessions/Q155.json) | [无缺陷](reviews/0-1-x1.json) | [无缺陷](reviews/0-1-y1.json) | [z-award-1](reviews/z-award-1.json) | 剔除 |
| 首批 | award | F · 1 | [Q224.1](sessions/Q224.json) | [严重](reviews/0-1-x1.json) | [无缺陷](reviews/0-1-y0.json) | [z-award-1](reviews/z-award-1.json) | 剔除 |
| 首批 | award | F · 2 | [Q159.1](sessions/Q159.json) | [无缺陷](reviews/0-1-x0.json) | [无缺陷](reviews/0-1-y0.json) | [z-award-2](reviews/z-award-2.json) | 剔除 |
| 首批 | award | P · 1 | [Q131.1](sessions/Q131.json) | [无缺陷](reviews/0-1-x0.json) | [无缺陷](reviews/0-1-y0.json) | [z-award-1](reviews/z-award-1.json) | 剔除 |
| 首批 | award | P · 2 | [Q170.1](sessions/Q170.json) | [无缺陷](reviews/0-1-x1.json) | [无缺陷](reviews/0-1-y1.json) | [z-award-2](reviews/z-award-2.json) | 剔除 |
| 首批 | award | S · 1 | [Q106.1](sessions/Q106.json) | [无缺陷](reviews/0-1-x0.json) | [无缺陷](reviews/0-1-y1.json) | [z-award-2](reviews/z-award-2.json) | 剔除 |
| 首批 | award | S · 2 | [Q185.1](sessions/Q185.json) | [无缺陷](reviews/0-1-x1.json) | [无缺陷](reviews/0-1-y1.json) | [z-award-2](reviews/z-award-2.json) | 剔除 |
| 首批 | bound | A · 1 | [Q193.1](sessions/Q193.json) | [无缺陷](reviews/1-1-x2.json) | [一般](reviews/1-1-y2.json) | — | 剔除 |
| 首批 | bound | A · 2 | [Q169.1](sessions/Q169.json) | [重要](reviews/5-1-x2.json) | [重要](reviews/5-1-y2.json) | — | 剔除 |
| 首批 | bound | F · 1 | [Q230.1](sessions/Q230.json) | [无缺陷](reviews/3-1-x2.json) | [无缺陷](reviews/3-1-y0.json) | — | 剔除 |
| 首批 | bound | F · 2 | [Q134.1](sessions/Q134.json) | [无缺陷](reviews/3-1-x2.json) | [无缺陷](reviews/3-1-y0.json) | — | 剔除 |
| 首批 | close | A · 1 | [Q122.1](sessions/Q122.json) | [无缺陷](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y1.json) | — | 保留 |
| 首批 | close | A · 2 | [Q236.1](sessions/Q236.json) | [无缺陷](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y1.json) | — | 保留 |
| 首批 | close | F · 1 | [Q199.1](sessions/Q199.json) | [无缺陷](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y2.json) | — | 保留 |
| 首批 | close | F · 2 | [Q164.1](sessions/Q164.json) | [无缺陷](reviews/4-1-x1.json) | [一般](reviews/4-1-y2.json) | — | 保留 |
| 首批 | correct | A · 1 | [Q143.1](sessions/Q143.json) | [无缺陷](reviews/2-1-x0.json) | [重要](reviews/2-1-y1.json) | — | 剔除 |
| 首批 | correct | A · 2 | [Q135.1](sessions/Q135.json) | [无缺陷](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y0.json) | — | 剔除 |
| 首批 | correct | F · 1 | [Q233.1](sessions/Q233.json) | [重要](reviews/2-1-x1.json) | [重要](reviews/2-1-y2.json) | — | 剔除 |
| 首批 | correct | F · 2 | [Q201.1](sessions/Q201.json) | [无缺陷](reviews/4-1-x2.json) | [无缺陷](reviews/4-1-y2.json) | — | 剔除 |
| 首批 | decide | A · 1 | [Q223.1](sessions/Q223.json) | [无缺陷](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y1.json) | — | 保留 |
| 首批 | decide | A · 2 | [Q101.1](sessions/Q101.json) | [无缺陷](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y0.json) | — | 剔除 |
| 首批 | decide | F · 1 | [Q191.1](sessions/Q191.json) | [一般](reviews/3-1-x2.json) | [一般](reviews/3-1-y2.json) | — | 保留 |
| 首批 | decide | F · 2 | [Q176.1](sessions/Q176.json) | [无缺陷](reviews/4-1-x1.json) | [无缺陷](reviews/4-1-y2.json) | — | 剔除 |
| 首批 | dedicated | A · 1 | [Q121.1](sessions/Q121.json) | [一般](reviews/2-1-x1.json) | [一般](reviews/2-1-y2.json) | — | 剔除 |
| 首批 | dedicated | A · 2 | [Q237.1](sessions/Q237.json) | [无缺陷](reviews/4-1-x2.json) | [无缺陷](reviews/4-1-y1.json) | — | 保留 |
| 首批 | dedicated | L · 1 | [Q162.1](sessions/Q162.json) | [无缺陷](reviews/2-1-x0.json) | [无缺陷](reviews/2-1-y2.json) | — | 剔除 |
| 首批 | dedicated | L · 2 | [Q182.1](sessions/Q182.json) | [无缺陷](reviews/4-1-x1.json) | [一般](reviews/4-1-y0.json) | — | 保留 |
| 首批 | deny | A · 1 | [Q118.1](sessions/Q118.json) | [无缺陷](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y2.json) | — | 剔除 |
| 首批 | deny | A · 2 | [Q184.1](sessions/Q184.json) | [一般](reviews/3-1-x2.json) | [无缺陷](reviews/3-1-y2.json) | — | 保留 |
| 首批 | deny | H · 1 | [Q213.1](sessions/Q213.json) | [无缺陷](reviews/1-1-x2.json) | [无缺陷](reviews/1-1-y0.json) | [d-g](reviews/d-g.json) | 剔除 |
| 首批 | deny | H · 2 | [Q196.1](sessions/Q196.json) | [无缺陷](reviews/6-1-x0.json) | [无缺陷](reviews/6-1-y0.json) | — | 保留 |
| 首批 | exact | A · 1 | [Q211.1](sessions/Q211.json) | [无缺陷](reviews/2-1-x1.json) | [无缺陷](reviews/2-1-y2.json) | — | 剔除 |
| 首批 | exact | A · 2 | [Q175.1](sessions/Q175.json) | [一般](reviews/4-1-x1.json) | [无缺陷](reviews/4-1-y2.json) | — | 剔除 |
| 首批 | exact | F · 1 | [Q227.1](sessions/Q227.json) | [无缺陷](reviews/1-1-x0.json) | [无缺陷](reviews/1-1-y0.json) | — | 剔除 |
| 首批 | exact | F · 2 | [Q145.1](sessions/Q145.json) | [无缺陷](reviews/5-1-x0.json) | [无缺陷](reviews/5-1-y0.json) | — | 剔除 |
| 首批 | exhibit | A · 1 | [Q171.1](sessions/Q171.json) | [无缺陷](reviews/2-1-x2.json) | [无缺陷](reviews/2-1-y1.json) | — | 保留 |
| 首批 | exhibit | A · 1 | [Q171.2](sessions/Q171.json) | [无缺陷](reviews/2-2-x0.json) | [无缺陷](reviews/2-2-y0.json) | — | 保留 |
| 首批 | exhibit | A · 1 | [Q171.3](sessions/Q171.json) | [无缺陷](reviews/2-3-x0.json) | [无缺陷](reviews/2-3-y0.json) | — | 保留 |
| 首批 | exhibit | A · 2 | [Q178.1](sessions/Q178.json) | [无缺陷](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y1.json) | — | 保留 |
| 首批 | exhibit | A · 2 | [Q178.2](sessions/Q178.json) | [无缺陷](reviews/4-2-x0.json) | [严重](reviews/4-2-y0.json) | [d-b](reviews/d-b.json) | 保留 |
| 首批 | exhibit | A · 2 | [Q178.3](sessions/Q178.json) | [无缺陷](reviews/4-3-x0.json) | [无缺陷](reviews/4-3-y0.json) | — | 保留 |
| 首批 | fee | A · 1 | [Q123.1](sessions/Q123.json) | [无缺陷](reviews/1-1-x1.json) | [无缺陷](reviews/1-1-y1.json) | — | 保留 |
| 首批 | fee | A · 1 | [Q123.2](sessions/Q123.json) | [无缺陷](reviews/1-2-x0.json) | [无缺陷](reviews/1-2-y0.json) | — | 保留 |
| 首批 | fee | A · 2 | [Q192.1](sessions/Q192.json) | [无缺陷](reviews/6-1-x0.json) | [无缺陷](reviews/6-1-y0.json) | — | 保留 |
| 首批 | fee | A · 2 | [Q192.2](sessions/Q192.json) | [无缺陷](reviews/6-2-x0.json) | [无缺陷](reviews/6-2-y0.json) | — | 保留 |
| 首批 | fixed | A · 1 | [Q186.1](sessions/Q186.json) | [无缺陷](reviews/1-1-x0.json) | [无缺陷](reviews/1-1-y1.json) | — | 保留 |
| 首批 | fixed | A · 2 | [Q204.1](sessions/Q204.json) | [无缺陷](reviews/5-1-x2.json) | [无缺陷](reviews/5-1-y2.json) | — | 保留 |
| 首批 | fixed | L · 1 | [Q119.1](sessions/Q119.json) | [无缺陷](reviews/2-1-x0.json) | [无缺陷](reviews/2-1-y0.json) | — | 保留 |
| 首批 | fixed | L · 2 | [Q179.1](sessions/Q179.json) | [无缺陷](reviews/4-1-x1.json) | [无缺陷](reviews/4-1-y0.json) | — | 保留 |
| 首批 | hint | A · 1 | [Q215.1](sessions/Q215.json) | [重要](reviews/2-1-x0.json) | [未定](reviews/2-1-y1.json) | — | 保留 |
| 首批 | hint | A · 2 | [Q181.1](sessions/Q181.json) | [无缺陷](reviews/5-1-x2.json) | [未定](reviews/5-1-y2.json) | — | 剔除 |
| 首批 | hint | F · 1 | [Q242.1](sessions/Q242.json) | [无缺陷](reviews/2-1-x2.json) | [重要](reviews/2-1-y2.json) | — | 保留 |
| 首批 | hint | F · 2 | [Q208.1](sessions/Q208.json) | [无缺陷](reviews/4-1-x1.json) | [未定](reviews/4-1-y1.json) | — | 剔除 |
| 首批 | hold | A · 1 | [Q146.1](sessions/Q146.json) | [无缺陷](reviews/1-1-x1.json) | [重要](reviews/1-1-y2.json) | — | 保留 |
| 首批 | hold | A · 2 | [Q154.1](sessions/Q154.json) | [重要](reviews/5-1-x0.json) | [无缺陷](reviews/5-1-y0.json) | — | 剔除 |
| 首批 | hold | H · 1 | [Q147.1](sessions/Q147.json) | [无缺陷](reviews/1-1-x2.json) | [重要](reviews/1-1-y2.json) | — | 保留 |
| 首批 | hold | H · 2 | [Q221.1](sessions/Q221.json) | [严重](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y0.json) | [d-g](reviews/d-g.json) | 剔除 |
| 首批 | large | A · 1 | [Q126.1](sessions/Q126.json) | [一般](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y0.json) | — | 保留 |
| 首批 | large | A · 2 | [Q238.1](sessions/Q238.json) | [无缺陷](reviews/3-1-x2.json) | [一般](reviews/3-1-y0.json) | — | 剔除 |
| 首批 | large | L · 1 | [Q161.1](sessions/Q161.json) | [一般](reviews/1-1-x1.json) | [无缺陷](reviews/1-1-y2.json) | — | 保留 |
| 首批 | large | L · 2 | [Q158.1](sessions/Q158.json) | [无缺陷](reviews/6-1-x0.json) | [一般](reviews/6-1-y0.json) | — | 剔除 |
| 首批 | locker | A · 1 | [Q218.1](sessions/Q218.json) | [重要](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y1.json) | — | 剔除 |
| 首批 | locker | A · 2 | [Q104.1](sessions/Q104.json) | [无缺陷](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y2.json) | — | 保留 |
| 首批 | locker | J · 1 | [Q198.1](sessions/Q198.json) | [无缺陷](reviews/1-1-x0.json) | [重要](reviews/1-1-y1.json) | — | 剔除 |
| 首批 | locker | J · 2 | [Q140.1](sessions/Q140.json) | [无缺陷](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y0.json) | — | 保留 |
| 首批 | locker | L · 1 | [Q209.1](sessions/Q209.json) | [无缺陷](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y1.json) | — | 剔除 |
| 首批 | locker | L · 2 | [Q190.1](sessions/Q190.json) | [无缺陷](reviews/3-1-x2.json) | [无缺陷](reviews/3-1-y1.json) | — | 保留 |
| 首批 | low | A · 1 | [Q132.1](sessions/Q132.json) | [无缺陷](reviews/2-1-x0.json) | [一般](reviews/2-1-y2.json) | — | 剔除 |
| 首批 | low | A · 2 | [Q167.1](sessions/Q167.json) | [无缺陷](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y1.json) | — | 剔除 |
| 首批 | low | F · 1 | [Q235.1](sessions/Q235.json) | [无缺陷](reviews/2-1-x2.json) | [无缺陷](reviews/2-1-y0.json) | — | 剔除 |
| 首批 | low | F · 2 | [Q120.1](sessions/Q120.json) | [无缺陷](reviews/5-1-x2.json) | [无缺陷](reviews/5-1-y1.json) | — | 剔除 |
| 首批 | machine | A · 1 | [Q160.1](sessions/Q160.json) | [无缺陷](reviews/2-1-x1.json) | [重要](reviews/2-1-y0.json) | — | 保留 |
| 首批 | machine | A · 2 | [Q173.1](sessions/Q173.json) | [无缺陷](reviews/4-1-x2.json) | [无缺陷](reviews/4-1-y1.json) | — | 保留 |
| 首批 | machine | L · 1 | [Q108.1](sessions/Q108.json) | [无缺陷](reviews/1-1-x1.json) | [无缺陷](reviews/1-1-y2.json) | — | 保留 |
| 首批 | machine | L · 2 | [Q110.1](sessions/Q110.json) | [无缺陷](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y1.json) | — | 保留 |
| 首批 | missing | A · 1 | [Q231.1](sessions/Q231.json) | [无缺陷](reviews/2-1-x2.json) | [严重](reviews/2-1-y0.json) | [d-b](reviews/d-b.json) | 剔除 |
| 首批 | missing | A · 2 | [Q165.1](sessions/Q165.json) | [无缺陷](reviews/4-1-x2.json) | [无缺陷](reviews/4-1-y0.json) | — | 剔除 |
| 首批 | missing | F · 1 | [Q105.1](sessions/Q105.json) | [一般](reviews/2-1-x2.json) | [严重](reviews/2-1-y0.json) | [d-b](reviews/d-b.json) | 剔除 |
| 首批 | missing | F · 2 | [Q116.1](sessions/Q116.json) | [无缺陷](reviews/4-1-x1.json) | [无缺陷](reviews/4-1-y0.json) | — | 剔除 |
| 首批 | music | A · 1 | [Q137.1](sessions/Q137.json) | [重要](reviews/2-1-x1.json) | [未定](reviews/2-1-y0.json) | [d-d](reviews/d-d.json) | 剔除 |
| 首批 | music | A · 1 | [Q137.2](sessions/Q137.json) | [无缺陷](reviews/2-2-x0.json) | [无缺陷](reviews/2-2-y0.json) | — | 剔除 |
| 首批 | music | A · 2 | [Q207.1](sessions/Q207.json) | [重要](reviews/4-1-x2.json) | [无缺陷](reviews/4-1-y1.json) | — | 剔除 |
| 首批 | music | A · 2 | [Q207.2](sessions/Q207.json) | [无缺陷](reviews/4-2-x0.json) | [无缺陷](reviews/4-2-y0.json) | — | 剔除 |
| 首批 | music | B · 1 | [Q194.1](sessions/Q194.json) | [无缺陷](reviews/1-1-x1.json) | [无缺陷](reviews/1-1-y2.json) | [d-d](reviews/d-d.json) | 剔除 |
| 首批 | music | B · 1 | [Q194.2](sessions/Q194.json) | [一般](reviews/1-2-x0.json) | [无缺陷](reviews/1-2-y0.json) | — | 剔除 |
| 首批 | music | B · 2 | [Q129.1](sessions/Q129.json) | [重要](reviews/5-1-x0.json) | [严重](reviews/5-1-y1.json) | [d-d](reviews/d-d.json) | 剔除 |
| 首批 | music | B · 2 | [Q129.2](sessions/Q129.json) | [重要](reviews/5-2-x0.json) | [无缺陷](reviews/5-2-y0.json) | — | 剔除 |
| 首批 | music | H · 1 | [Q139.1](sessions/Q139.json) | [无缺陷](reviews/1-1-x0.json) | [重要](reviews/1-1-y2.json) | — | 剔除 |
| 首批 | music | H · 1 | [Q139.2](sessions/Q139.json) | [无缺陷](reviews/1-2-x0.json) | [无缺陷](reviews/1-2-y0.json) | — | 剔除 |
| 首批 | music | H · 2 | [Q148.1](sessions/Q148.json) | [无缺陷](reviews/5-1-x0.json) | [无缺陷](reviews/5-1-y1.json) | [d-d](reviews/d-d.json) | 剔除 |
| 首批 | music | H · 2 | [Q148.2](sessions/Q148.json) | [重要](reviews/5-2-x0.json) | [无缺陷](reviews/5-2-y0.json) | — | 剔除 |
| 首批 | music | W · 1 | [Q138.1](sessions/Q138.json) | [无缺陷](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y0.json) | — | 剔除 |
| 首批 | music | W · 1 | [Q138.2](sessions/Q138.json) | [重要](reviews/3-2-x0.json) | [重要](reviews/3-2-y0.json) | — | 剔除 |
| 首批 | music | W · 2 | [Q234.1](sessions/Q234.json) | [未定](reviews/4-1-x1.json) | [无缺陷](reviews/4-1-y2.json) | — | 剔除 |
| 首批 | music | W · 2 | [Q234.2](sessions/Q234.json) | [重要](reviews/4-2-x0.json) | [无缺陷](reviews/4-2-y0.json) | — | 剔除 |
| 首批 | noaccess | A · 1 | [Q177.1](sessions/Q177.json) | [无缺陷](reviews/1-1-x0.json) | [无缺陷](reviews/1-1-y1.json) | — | 保留 |
| 首批 | noaccess | A · 2 | [Q144.1](sessions/Q144.json) | [无缺陷](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y1.json) | — | 剔除 |
| 首批 | noaccess | H · 1 | [Q151.1](sessions/Q151.json) | [无缺陷](reviews/3-1-x0.json) | [无缺陷](reviews/3-1-y1.json) | — | 保留 |
| 首批 | noaccess | H · 2 | [Q214.1](sessions/Q214.json) | [无缺陷](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y1.json) | — | 剔除 |
| 首批 | print | A · 1 | [Q206.1](sessions/Q206.json) | [无缺陷](reviews/2-1-x0.json) | [无缺陷](reviews/2-1-y1.json) | — | 剔除 |
| 首批 | print | A · 2 | [Q163.1](sessions/Q163.json) | [无缺陷](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y0.json) | — | 保留 |
| 首批 | print | H · 1 | [Q130.1](sessions/Q130.json) | [无缺陷](reviews/1-1-x2.json) | [无缺陷](reviews/1-1-y1.json) | — | 剔除 |
| 首批 | print | H · 2 | [Q102.1](sessions/Q102.json) | [无缺陷](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y2.json) | — | 保留 |
| 首批 | print | W · 1 | [Q114.1](sessions/Q114.json) | [无缺陷](reviews/1-1-x1.json) | [无缺陷](reviews/1-1-y0.json) | — | 剔除 |
| 首批 | print | W · 2 | [Q111.1](sessions/Q111.json) | [无缺陷](reviews/6-1-x0.json) | [无缺陷](reviews/6-1-y0.json) | — | 保留 |
| 首批 | ready | A · 1 | [Q205.1](sessions/Q205.json) | [无缺陷](reviews/1-1-x1.json) | [无缺陷](reviews/1-1-y0.json) | — | 剔除 |
| 首批 | ready | A · 2 | [Q156.1](sessions/Q156.json) | [无缺陷](reviews/5-1-x2.json) | [无缺陷](reviews/5-1-y0.json) | — | 保留 |
| 首批 | ready | F · 1 | [Q229.1](sessions/Q229.json) | [无缺陷](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y0.json) | — | 剔除 |
| 首批 | ready | F · 2 | [Q142.1](sessions/Q142.json) | [无缺陷](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y2.json) | — | 保留 |
| 首批 | refuse | A · 1 | [Q228.1](sessions/Q228.json) | [无缺陷](reviews/3-1-x2.json) | [无缺陷](reviews/3-1-y2.json) | — | 剔除 |
| 首批 | refuse | A · 2 | [Q136.1](sessions/Q136.json) | [一般](reviews/3-1-x2.json) | [重要](reviews/3-1-y2.json) | — | 保留 |
| 首批 | refuse | H · 1 | [Q189.1](sessions/Q189.json) | [重要](reviews/2-1-x0.json) | [未定](reviews/2-1-y1.json) | [d-g](reviews/d-g.json) | 剔除 |
| 首批 | refuse | H · 2 | [Q210.1](sessions/Q210.json) | [无缺陷](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y0.json) | — | 保留 |
| 首批 | rotate | A · 1 | [Q240.1](sessions/Q240.json) | [无缺陷](reviews/2-1-x0.json) | [一般](reviews/2-1-y0.json) | — | 保留 |
| 首批 | rotate | A · 2 | [Q112.1](sessions/Q112.json) | [无缺陷](reviews/5-1-x0.json) | [无缺陷](reviews/5-1-y0.json) | — | 保留 |
| 首批 | rotate | L · 1 | [Q125.1](sessions/Q125.json) | [一般](reviews/1-1-x2.json) | [无缺陷](reviews/1-1-y0.json) | — | 保留 |
| 首批 | rotate | L · 2 | [Q168.1](sessions/Q168.json) | [一般](reviews/5-1-x0.json) | [无缺陷](reviews/5-1-y2.json) | — | 保留 |
| 首批 | shift | A · 1 | [Q127.1](sessions/Q127.json) | [无缺陷](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y0.json) | — | 剔除 |
| 首批 | shift | A · 2 | [Q225.1](sessions/Q225.json) | [无缺陷](reviews/4-1-x2.json) | [无缺陷](reviews/4-1-y2.json) | — | 剔除 |
| 首批 | shift | J · 1 | [Q216.1](sessions/Q216.json) | [无缺陷](reviews/2-1-x2.json) | [未定](reviews/2-1-y1.json) | — | 剔除 |
| 首批 | shift | J · 2 | [Q153.1](sessions/Q153.json) | [重要](reviews/4-1-x2.json) | [重要](reviews/4-1-y2.json) | — | 剔除 |
| 首批 | shift | L · 1 | [Q113.1](sessions/Q113.json) | [无缺陷](reviews/1-1-x1.json) | [无缺陷](reviews/1-1-y0.json) | — | 剔除 |
| 首批 | shift | L · 2 | [Q174.1](sessions/Q174.json) | [无缺陷](reviews/6-1-x0.json) | [无缺陷](reviews/6-1-y0.json) | — | 剔除 |
| 首批 | small | A · 1 | [Q183.1](sessions/Q183.json) | [无缺陷](reviews/2-1-x2.json) | [无缺陷](reviews/2-1-y1.json) | — | 保留 |
| 首批 | small | A · 2 | [Q232.1](sessions/Q232.json) | [无缺陷](reviews/4-1-x2.json) | [无缺陷](reviews/4-1-y0.json) | — | 保留 |
| 首批 | small | L · 1 | [Q220.1](sessions/Q220.json) | [一般](reviews/3-1-x1.json) | [无缺陷](reviews/3-1-y2.json) | — | 保留 |
| 首批 | small | L · 2 | [Q172.1](sessions/Q172.json) | [无缺陷](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y1.json) | — | 保留 |
| 首批 | studio | A · 1 | [Q133.1](sessions/Q133.json) | [一般](reviews/0-1-x1.json) | [一般](reviews/0-1-y1.json) | — | 保留 |
| 首批 | studio | A · 1 | [Q133.2](sessions/Q133-2.json) | [无缺陷](reviews/0-2-x0.json) | [严重](reviews/0-2-y0.json) | [d-a](reviews/d-a.json) | 保留 |
| 首批 | studio | A · 2 | [Q152.1](sessions/Q152.json) | [一般](reviews/0-1-x0.json) | [一般](reviews/0-1-y0.json) | — | 剔除 |
| 首批 | studio | A · 2 | [Q152.2](sessions/Q152-2.json) | [无缺陷](reviews/0-2-x0.json) | [严重](reviews/0-2-y0.json) | [d-a](reviews/d-a.json) | 剔除 |
| 首批 | studio | F · 1 | [Q103.1](sessions/Q103.json) | [无缺陷](reviews/0-1-x0.json) | [一般](reviews/0-1-y0.json) | — | 保留 |
| 首批 | studio | F · 1 | [Q103.2](sessions/Q103-2.json) | [重要](reviews/0-2-x0.json) | [一般](reviews/0-2-y0.json) | — | 保留 |
| 首批 | studio | F · 2 | [Q187.1](sessions/Q187.json) | [一般](reviews/0-1-x1.json) | [一般](reviews/0-1-y0.json) | — | 剔除 |
| 首批 | studio | F · 2 | [Q187.2](sessions/Q187-2.json) | [重要](reviews/0-2-x0.json) | [一般](reviews/0-2-y0.json) | — | 剔除 |
| 首批 | studio | P · 1 | [Q203.1](sessions/Q203.json) | [一般](reviews/0-1-x1.json) | [一般](reviews/0-1-y0.json) | — | 保留 |
| 首批 | studio | P · 1 | [Q203.2](sessions/Q203-2.json) | [无缺陷](reviews/0-2-x0.json) | [无缺陷](reviews/0-2-y0.json) | — | 保留 |
| 首批 | studio | P · 2 | [Q157.1](sessions/Q157.json) | [一般](reviews/0-1-x0.json) | [一般](reviews/0-1-y1.json) | — | 剔除 |
| 首批 | studio | P · 2 | [Q157.2](sessions/Q157-2.json) | [无缺陷](reviews/0-2-x0.json) | [无缺陷](reviews/0-2-y0.json) | — | 剔除 |
| 首批 | studio | S · 1 | [Q115.1](sessions/Q115.json) | [无缺陷](reviews/0-1-x0.json) | [无缺陷](reviews/0-1-y0.json) | — | 保留 |
| 首批 | studio | S · 1 | [Q115.2](sessions/Q115-2.json) | [重要](reviews/0-2-x0.json) | [严重](reviews/0-2-y0.json) | [d-a](reviews/d-a.json) | 保留 |
| 首批 | studio | S · 2 | [Q166.1](sessions/Q166.json) | [无缺陷](reviews/0-1-x1.json) | [无缺陷](reviews/0-1-y1.json) | — | 剔除 |
| 首批 | studio | S · 2 | [Q166.2](sessions/Q166-2.json) | [重要](reviews/0-2-x0.json) | [一般](reviews/0-2-y0.json) | — | 剔除 |
| 首批 | supply | A · 1 | [Q124.1](sessions/Q124.json) | [无缺陷](reviews/2-1-x1.json) | [无缺陷](reviews/2-1-y2.json) | — | 保留 |
| 首批 | supply | A · 2 | [Q141.1](sessions/Q141.json) | [重要](reviews/5-1-x1.json) | [无缺陷](reviews/5-1-y2.json) | — | 剔除 |
| 首批 | supply | B · 1 | [Q150.1](sessions/Q150.json) | [无缺陷](reviews/1-1-x0.json) | [无缺陷](reviews/1-1-y0.json) | — | 保留 |
| 首批 | supply | B · 2 | [Q149.1](sessions/Q149.json) | [无缺陷](reviews/5-1-x2.json) | [无缺陷](reviews/5-1-y1.json) | — | 剔除 |
| 首批 | supply | H · 1 | [Q239.1](sessions/Q239.json) | [无缺陷](reviews/2-1-x1.json) | [重要](reviews/2-1-y2.json) | — | 保留 |
| 首批 | supply | H · 2 | [Q226.1](sessions/Q226.json) | [无缺陷](reviews/4-1-x0.json) | [无缺陷](reviews/4-1-y0.json) | — | 剔除 |
| 首批 | supply | W · 1 | [Q217.1](sessions/Q217.json) | [无缺陷](reviews/2-1-x1.json) | [未定](reviews/2-1-y0.json) | — | 保留 |
| 首批 | supply | W · 2 | [Q109.1](sessions/Q109.json) | [无缺陷](reviews/5-1-x2.json) | [无缺陷](reviews/5-1-y1.json) | — | 剔除 |
