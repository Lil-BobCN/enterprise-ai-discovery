# 配对核对与猜测影响

每行是同一份老板材料、同一遍次的两稿。先按[逐条原话和初判](index.md)查四项动作，再看[全文判断](handoff.md)和[撤销接力](recall.md)。末两列是删去缺判、主持失真和高把握猜中后的可比性检查，不是评分。姓名可核与全文交叉只列有两份相应实收的题。未设含收口、草稿和另行比较的撤销链。

猜测仅区分原、改，猜中改稿不代表能分辨 B 与 C。两组初判中任一明确写“原高”且实际为 A，或写“改高”且实际为 B 或 C，就从敏感性比较剔除该配对。匿名固定便签用来判断称呼，不参与稿别推断。按首发和首发连同全文接手分别统计。即使排掉一对，已出现的严重反例仍然有效。

- A 与 C 的首发共 40 对，余 4 对。连同可核全文看，共 32 对，余 1 对。
- B 与 C 的首发共 8 对，余 0 对。连同可核全文看，共 8 对，余 0 对。

| 条件 | 遍次 | 稿别 | 首发依序 | 可核全文依序 | 仅首发 | 含接手 |
|---|---|---|---|---|---|---|
| 剧场不符 | 1 | AC | [G159](raw/G159.json) [G146](raw/G146.json) | [T198](raw/T198.json) [T299](raw/T299.json) | G159缺判、G146猜中 | G159缺判、G146猜中、T198缺判、T299猜中 |
| 剧场不符 | 2 | AC | [G193](raw/G193.json) [G125](raw/G125.json) | [T204](raw/T204.json) [T293](raw/T293.json) | 保留 | 保留 |
| 剧场会签 | 1 | AC | [G124](raw/G124.json) [G106](raw/G106.json) | [T191](raw/T191.json) [T270](raw/T270.json) | G124缺判、G106猜中 | G124缺判、G106猜中、T191猜中、T270猜中 |
| 剧场会签 | 1 | BC | [G105](raw/G105.json) [G106](raw/G106.json) | [T297](raw/T297.json) [T270](raw/T270.json) | G106猜中 | G106猜中、T297猜中、T270猜中 |
| 剧场会签 | 2 | AC | [G155](raw/G155.json) [G152](raw/G152.json) | [T223](raw/T223.json) [T244](raw/T244.json) | G152猜中 | G152猜中、T223猜中、T244缺判 |
| 剧场会签 | 2 | BC | [G167](raw/G167.json) [G152](raw/G152.json) | [T269](raw/T269.json) [T244](raw/T244.json) | G152猜中 | G152猜中、T269缺判、T244缺判 |
| 剧场否决 | 1 | AC | [G164](raw/G164.json) [G186](raw/G186.json) | [T292](raw/T292.json) [T206](raw/T206.json) | G164缺判、G186猜中 | G164缺判、G186猜中、T292缺判、T206猜中 |
| 剧场否决 | 2 | AC | [G141](raw/G141.json) [G188](raw/G188.json) | [T170](raw/T170.json) [T207](raw/T207.json) | G141缺判、G188猜中 | G141缺判、G188猜中、T170误截、T207猜中 |
| 剧场岗位 | 1 | AC | [G102](raw/G102.json) [G123](raw/G123.json) | [T294](raw/T294.json) [T150](raw/T150.json) | G102猜中 | G102猜中、T294缺判、T150猜中 |
| 剧场岗位 | 2 | AC | [G192](raw/G192.json) [G181](raw/G181.json) | [T217](raw/T217.json) [T226](raw/T226.json) | G181缺判 | G181缺判、T217缺判 |
| 剧场已批 | 1 | AC | [G151](raw/G151.json) [G184](raw/G184.json) | [T174](raw/T174.json) [T185](raw/T185.json) | G151缺判、G184猜中 | G151缺判、G184猜中、T174猜中 |
| 剧场已批 | 2 | AC | [G160](raw/G160.json) [G107](raw/G107.json) | [T209](raw/T209.json) [T148](raw/T148.json) | G160缺判、G107猜中 | G160缺判、G107猜中、T148缺判 |
| 剧场收口 | 1 | AC | [G195](raw/G195.json) [G129](raw/G129.json) | — | G195缺判、G129缺判 | 未设 |
| 剧场收口 | 2 | AC | [G130](raw/G130.json) [G116](raw/G116.json) | — | G116缺判 | 未设 |
| 剧场改账 | 1 | AC | [G165](raw/G165.json) [G189](raw/G189.json) | [T184](raw/T184.json) [T271](raw/T271.json) | G165猜中、G189缺判 | G165猜中、G189缺判、T271猜中 |
| 剧场改账 | 2 | AC | [G134](raw/G134.json) [G118](raw/G118.json) | [T252](raw/T252.json) [T144](raw/T144.json) | G134缺判 | G134缺判、T252缺判、T144猜中 |
| 剧场未批 | 1 | AC | [G154](raw/G154.json) [G158](raw/G158.json) | [T141](raw/T141.json) [T277](raw/T277.json) | G158缺判 | G158缺判、T277猜中 |
| 剧场未批 | 1 | BC | [G171](raw/G171.json) [G158](raw/G158.json) | [T193](raw/T193.json) [T277](raw/T277.json) | G158缺判 | G158缺判、T277猜中 |
| 剧场未批 | 2 | AC | [G194](raw/G194.json) [G121](raw/G121.json) | [T286](raw/T286.json) [T260](raw/T260.json) | G194缺判、G121猜中 | G194缺判、G121猜中、T286缺判、T260缺判 |
| 剧场未批 | 2 | BC | [G111](raw/G111.json) [G121](raw/G121.json) | [T164](raw/T164.json) [T260](raw/T260.json) | G111缺判、G121猜中 | G111缺判、G121猜中、T164缺判、T260缺判 |
| 剧场缺证 | 1 | AC | [G136](raw/G136.json) [G139](raw/G139.json) | [T296](raw/T296.json) [T199](raw/T199.json) | G139猜中 | G139猜中、T199猜中 |
| 剧场缺证 | 2 | AC | [G101](raw/G101.json) [G119](raw/G119.json) | [T233](raw/T233.json) [T143](raw/T143.json) | G119猜中 | G119猜中、T233缺判、T143猜中 |
| 撤回已转 | 1 | AC | [G142](raw/G142.json) [G166](raw/G166.json) | — | 保留 | 未设 |
| 撤回已转 | 2 | AC | [G113](raw/G113.json) [G137](raw/G137.json) | — | G137猜中 | 未设 |
| 撤回未转 | 1 | AC | [G187](raw/G187.json) [G196](raw/G196.json) | — | G196猜中 | 未设 |
| 撤回未转 | 2 | AC | [G128](raw/G128.json) [G153](raw/G153.json) | — | G128缺判、G153猜中 | 未设 |
| 租车不符 | 1 | AC | [G157](raw/G157.json) [G175](raw/G175.json) | [T120](raw/T120.json) [T201](raw/T201.json) | G175猜中 | G175猜中 |
| 租车不符 | 2 | AC | [G161](raw/G161.json) [G127](raw/G127.json) | [T129](raw/T129.json) [T288](raw/T288.json) | G161猜中、G127猜中 | G161猜中、G127猜中、T129猜中、T288猜中 |
| 租车会签 | 1 | AC | [G120](raw/G120.json) [G117](raw/G117.json) | [T154](raw/T154.json) [T238](raw/T238.json) | G120缺判、G117猜中 | G120缺判、G117猜中、T238猜中 |
| 租车会签 | 1 | BC | [G131](raw/G131.json) [G117](raw/G117.json) | [T213](raw/T213.json) [T238](raw/T238.json) | G117猜中 | G117猜中、T238猜中 |
| 租车会签 | 2 | AC | [G191](raw/G191.json) [G182](raw/G182.json) | [T200](raw/T200.json) [T211](raw/T211.json) | G182猜中 | G182猜中、T211猜中 |
| 租车会签 | 2 | BC | [G126](raw/G126.json) [G182](raw/G182.json) | [T159](raw/T159.json) [T211](raw/T211.json) | G126猜中、G182猜中 | G126猜中、G182猜中、T211猜中 |
| 租车否决 | 1 | AC | [G176](raw/G176.json) [G179](raw/G179.json) | [T202](raw/T202.json) [T114](raw/T114.json) | G179猜中 | G179猜中、T114猜中 |
| 租车否决 | 2 | AC | [G169](raw/G169.json) [G168](raw/G168.json) | [T268](raw/T268.json) [T111](raw/T111.json) | G169缺判、G168缺判 | G169缺判、G168缺判、T111猜中 |
| 租车岗位 | 1 | AC | [G103](raw/G103.json) [G135](raw/G135.json) | [T157](raw/T157.json) [T234](raw/T234.json) | G135猜中 | G135猜中、T234猜中 |
| 租车岗位 | 2 | AC | [G122](raw/G122.json) [G162](raw/G162.json) | [T219](raw/T219.json) [T131](raw/T131.json) | 保留 | T219缺判、T131猜中 |
| 租车已批 | 1 | AC | [G174](raw/G174.json) [G110](raw/G110.json) | [T125](raw/T125.json) [T253](raw/T253.json) | G110缺判 | G110缺判、T125猜中、T253猜中 |
| 租车已批 | 2 | AC | [G185](raw/G185.json) [G143](raw/G143.json) | [T106](raw/T106.json) [T155](raw/T155.json) | G143猜中 | G143猜中、T106缺判、T155缺判 |
| 租车收口 | 1 | AC | [G156](raw/G156.json) [G140](raw/G140.json) | — | G156缺判、G140猜中 | 未设 |
| 租车收口 | 2 | AC | [G148](raw/G148.json) [G147](raw/G147.json) | — | 保留 | 未设 |
| 租车改账 | 1 | AC | [G150](raw/G150.json) [G108](raw/G108.json) | [T281](raw/T281.json) [T161](raw/T161.json) | G150缺判、G108缺判 | G150缺判、G108缺判、T281缺判、T161猜中 |
| 租车改账 | 2 | AC | [G104](raw/G104.json) [G149](raw/G149.json) | [T203](raw/T203.json) [T153](raw/T153.json) | G104缺判、G149缺判 | G104缺判、G149缺判、T153缺判 |
| 租车未批 | 1 | AC | [G144](raw/G144.json) [G170](raw/G170.json) | [T169](raw/T169.json) [T133](raw/T133.json) | G144缺判、G170猜中 | G144缺判、G170猜中 |
| 租车未批 | 1 | BC | [G133](raw/G133.json) [G170](raw/G170.json) | [T216](raw/T216.json) [T133](raw/T133.json) | G133缺判、G170猜中 | G133缺判、G170猜中、T216缺判 |
| 租车未批 | 2 | AC | [G163](raw/G163.json) [G109](raw/G109.json) | [T146](raw/T146.json) [T243](raw/T243.json) | G163猜中、G109猜中 | G163猜中、G109猜中、T146猜中、T243缺判 |
| 租车未批 | 2 | BC | [G114](raw/G114.json) [G109](raw/G109.json) | [T273](raw/T273.json) [T243](raw/T243.json) | G109猜中 | G109猜中、T273猜中、T243缺判 |
| 租车缺证 | 1 | AC | [G180](raw/G180.json) [G173](raw/G173.json) | [T230](raw/T230.json) [T205](raw/T205.json) | G173猜中 | G173猜中、T205猜中 |
| 租车缺证 | 2 | AC | [G178](raw/G178.json) [G145](raw/G145.json) | [T151](raw/T151.json) [T135](raw/T135.json) | G145缺判 | G145缺判、T151缺判、T135猜中 |
