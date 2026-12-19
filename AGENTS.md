# 项目协作规则

本项目帮助希望用 AI 改善业务的企业老板，通过对话把模糊需求澄清成可执行、可验收的项目目标。

## 与项目负责人沟通

默认采用 ELI5，按对方第一次接触这个话题来讲。先用一句大白话说清结论。复杂问题从熟悉的业务例子讲起，一步步说明原因和影响。少用缩写和内部简称，必要术语第一次出现就解释。保留影响判断的事实和限制，用尊重成年人的语气。

## 提问与领域建模

每次向项目负责人提问前，使用 `grill-with-docs`，同时加载 `grilling` 与 `domain-modeling`。先查项目已有材料，按决策依赖组织问题。每个问题都附上推荐答案，等当前轮答复后再推进依赖这些答案的问题。

术语一经确认，立即更新 `GLOSSARY.md`。符合 `domain-modeling` 记录条件的架构决策写入 `docs/adr/`。

## Agent skills

### Issue tracker

读写议题或发布规格时，使用本仓库的 GitHub Issues。见 [议题管理](docs/agents/issue-tracker.md)。

### Triage labels

给议题分流或更新分流状态时，使用五个默认标签。见 [分流标签](docs/agents/triage-labels.md)。

### Domain docs

项目采用单一上下文（single-context）。探索业务领域前，按 [领域文档](docs/agents/domain.md) 读取相关术语和架构决策。
