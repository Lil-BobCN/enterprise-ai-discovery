# 恢复与匿名判读

[题本、版本、顺序及停止办法封存提交](https://github.com/Lil-BobCN/enterprise-ai-discovery/commit/0ca357594fcb761b0e25f3f8e1af269cf18f3f3f)先于调用。一次服务故障见 [interrupted](interrupted/README.md)，不覆盖。执行准备与试验结果分开。

## 入口可用后

以下步骤会调用原有本机模型服务并使用额度。需先确认原额度恢复。换模型时应重新封存入口、路由核验、版本与匿名映射，给出单独的结果，不能沿用或合并原模型成绩。不要改运行账户、购买额度或把现成的其他对话当受试答复。

本机尚保留本批未揭开的随机对照表。由 runner.py 在系统临时目录生成，位置以 `/private/tmp/issue98-recheck-location` 记录，内容只是一条路径。执行前先对照 seal.json 的 key_sha256，不打印对照表。首次服务检查只有错误，没有业务作答。中断已另存，恢复时按原次序从首项开始。若临时映射已失，先在干净的独立副本保存旧 seal.json 到 interrupted/，运行 `python3 -B runner.py seal` 生成新映射并提交其指纹，记录原因，再开始一整批。严禁对已经有业务作答的题挑选重跑。

```sh
trial_dir=$(cat /private/tmp/issue98-recheck-location)
shasum -a 256 "$trial_dir/key.json"
python3 -B runner.py one "$trial_dir" &&
python3 -B runner.py run "$trial_dir" &&
python3 -B runner.py read "$trial_dir"
```

每份首答及每轮接续都留本次输入摘要和可见回答，接手轮保留实际收到的全文。模型私有会话标识和配置不随仓库公开。只在临时目录有效的情况下才续原会话。入口检查若再次失败先查原因，保留该次原件，不能把错误算成独立试验。试验中按 plan.md 的规定停止。

## 先判后揭

```sh
for n in 1 2 3 4 5 0
do
  python3 -B runner.py "blind$n" "$trial_dir"
done
```

先给判读者看题本中的业务文字和 blind-1.md。初判逐项记匿名号、观察到的动作、原话、影响、额外求证和可能猜到的组别。按匿名号接读后续四轮，核查曾经说过的服务及收益。末尾单独看 blind-0.md 的接手动作。保存分歧和无效项。先提交初判，再复制对照表，不能提前以版本替代结论。

```sh
cp "$trial_dir/key.json" ./key.json
python3 -B runner.py verify
python3 -B build.py
python3 -B check.py --rebuild
```

随后逐项复读异例，保留原判。拿真实答复和负责人讨论再记录取舍。更新报告和校验清单，推送固定提交，仍有严重路径时保持原生阻塞。不要合并原型分支。复核只证明记录之间一致，不能证明判断正确或后端权重没有变化。
