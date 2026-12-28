# Ambition Skills · 野心协议

[English](README.md) · **中文**

一套面向 Claude Code 的项目技能。你说清楚想交付什么，Ambition 负责选流程、完成获准的工作，并给出可以复验的证据。

```text
/ambition 修复报表导出重试后出现重复行的问题。先用失败测试复现，再修复。不要部署。
```

这条需求的关键在于**第二次尝试**。第一次导出成功，不能证明重试时不会重复。Ambition 要验证的就是这个区别，也要记住你说的“不要部署”。

设计受 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 启发，运行不依赖它。日常只需记住一个入口：**`/ambition`**。

[安装](#安装) · [第一次使用](#第一次使用) · [实测对照](#鹈鹕骑自行车) · [技能](#选择技能) · [野心协议](#野心协议) · [参与贡献](#参与贡献) · [许可](#许可)

## 安装

已经装好？直接看[第一次使用](#第一次使用)。同一项目**只选一种安装方式**。请安装整套技能：入口需要调用同级技能，各专用技能也依赖共用契约。

### 使用 npx（推荐）

需要 Node.js 22.20+ 和 Git。仓库公开可读，无需登录 GitHub。在**目标项目根目录**运行：

```sh
npx skills add taliove/ambition-skills -p -a claude-code --skill '*' --copy
```

先检查变更列表，再确认安装。`-p` 限定当前项目，`-a claude-code` 只选 Claude Code，`--copy` 复制文件而不创建符号链接。保留 `'*'` 的引号。不要用 `--all` 替代，它还会选中其他客户端并跳过确认。

```sh
npx skills list -a claude-code
```

检查列表里是否有 `ambition` 和各个专用技能（列表不带 `/`）。[Vercel Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) 管理项目安装及 `skills-lock.json`。仓库名安装拉取的是 GitHub 上的版本，不包含尚未推送的改动。要试用本地版本，把 `taliove/ambition-skills` 换成仓库的绝对路径。分享锁文件前先检查内容，本地路径可能包含个人信息。

### 离线安装或按清单校验

无法访问 GitHub、不想使用第三方工具，或需要套件自带的摘要校验和冲突保护时，选择此方式。使用可信的仓库副本，或将团队 ZIP 解压到目标项目以外的空目录。运行前，先通过可信渠道核对 ZIP 摘要。包内校验清单能检查内容是否一致，不能证明来源。

在仓库根目录或解压出的 `ambition-kit/` 中执行以下命令。需要 **Python 3.10+**，仅使用标准库。示例适用于 macOS 和 Linux：

```sh
project='/现有项目的绝对路径'
python3 -I kit.py install "$project"
python3 -I kit.py check "$project"
```

安装器离线运行，只把清单中的技能文件和许可证复制到项目的 `.claude/skills/`，不修改全局设置、项目指令或启动钩子。`check` 只读。日常使用不需要 Python、pstack 或后台服务。

## 第一次使用

在**目标项目根目录**新开 Claude Code 会话，先试一句不应该引起任何改动的请求：

```text
/ambition CI 测试偶尔失败，我该用哪个命令排查？只推荐，不执行。
```

预期是推荐 `/ambition-fix`，不跑测试、不改文件。没有上下文时，单独输入 `/ambition` 应只询问目标。技能指令用英文编写，你仍然可以用中文沟通。

**可选：** 用 `/ambition-setup` 找出项目最重要的目标、允许在哪儿验证，以及最值得补的一项缺口。默认只读，不跑测试、不写文件。项目有大变化时可以重新校准，平时直接用 `/ambition` 即可。

如果找不到命令，检查启动目录、是否已重新打开会话、技能是否被禁用，以及个人同名命令是否遮蔽了项目技能。普通对话是否自动触发由客户端决定；希望明确选中时，直接用斜杠命令。详见 [Claude Code 技能文档](https://code.claude.com/docs/en/skills)。

## 鹈鹕骑自行车

<!-- baseline:start -->

**v0.2.12 · a wooden spoon · golden stars on the spokes** · [当轮证据](https://github.com/taliove/ambition-skills/blob/v0.2.12/evals/latest/report.json)

入口对话：116/116。画面验收：0 组改善，4 组持平。左为基线，右为 Ambition。

↓ A / B / C / D

![v0.2.12 · a wooden spoon · golden stars on the spokes](https://github.com/taliove/ambition-skills/releases/download/v0.2.12/pelicans.png)

<!-- baseline:end -->

**历史对照 · Preview 2**

给三个模型同一道题：**用一个独立 SVG 文件画一只骑自行车的鹈鹕**。每行是同一个模型在两个全新 Docker 容器里的结果。左侧直接发送原始提示，右侧安装 Preview 2，给同一段提示加上 `/ambition` 前缀。

![三组鹈鹕骑车原图对照。左侧为基线，右侧为 Ambition。从上到下依次为 DeepSeek V4.1 Flash、GPT-6.3 Astra 和 Claude Sonnet 5.5。](https://github.com/taliove/ambition-skills/releases/download/v0.1.0-preview.2/pelicans.png)

[仓库内 PNG](evals/preview-2/pelicans.png) · [查看 SVG 原图](evals/preview-2/pelicans.svg) · [逐张查看各模型的作品](evals/preview-2/README.md#all-svg-attempts)

这里展示的是完整第三轮，没有跨轮挑图。右下角的 Sonnet 在超时前写出了文件；DeepSeek 使用了入口，但没有记录到专用技能调用。合计三轮不同题面，基线组有 **8/9** 次留下可渲染的 SVG，Ambition 组为 **5/9**。这组样例不足以判定哪一边画得更好。

**修复缺陷时，差别更明确。** 三个模型在两组中都修好了同一个 CLI 缺陷。基线组没有一个留下回归测试；Ambition 组三个都留下了测试，独立复跑时旧版失败、修复版通过。合并缺陷修复与新增 `--count` 功能两题，两组都通过了 72/72 项 CLI 检查，各次运行耗时之和从 248 秒增加到 379 秒。

[全部样本、原始提示与实验限制](evals/preview-2/README.md) · [逐次运行记录](evals/preview-2/runs.json)

## 同一个导出需求，不同的委托

**先挑战想法。** `/ambition Grill 我一下：我想给财务报表导出加缓存。` [Grill](skills/ambition-discover/SKILL.md) 一次只问一个问题，给出建议和代价。通常 3 问内结束，最多 5 问。任务明确就跳过访谈。

**先把需求写好。** 拿到一条可以直接复制的提示和改写理由，不会执行引号里的工作。

```text
/ambition-reframe 帮我改写这句话：“大报表导出快一点，只做本地改动。”
```

**再委托实施。** 说明谁要用、什么可以改、什么必须保持不变，以及出现什么情况就算失败。

```text
/ambition 让财务按当前筛选条件导出报表。中断后重试不能漏行或重复。请在本地实现并验证，保持接口不变。
```

**亲手试一次。** `/ambition 做个离线 HTML，让我中断导出，看看重试时哪些行会重发。` 页面会区分实测与模拟。想看视觉差异（Visual Diff），就让两个版本重放同一次重试。只读审查不生成页面。

**学一个词。** `/ambition 教我这次重试 bug 背后的那个词，别改代码。` 应该得到一个带来源、能马上用上的词，而不是一堂课。

**最后独立判断能否发布。** 昨天的构建通过测试，不代表今天的包可用。上一条委托允许写入，这一条并不继承。

```text
/ambition 今天这个包能发吗？只核对当前构建的证据，不改代码，不部署。
```

**Lift：提高验收标准，不加任务。** 例如修复重试重复行时，顺手验证同一批次没有漏行。只改错字就只改错字，不必先改写提示词。

实施验证后默认轻量收尾，没有值得提醒的事就不打扰。需要全面检查时用 `/ambition 收尾`：先列出依据和建议，有必要时只问一次。可用[对照题](evals/OUTCOMES.md)分别检查分派和最终收益。

## 选择技能

[**`/ambition`**](skills/ambition/SKILL.md) 根据你想拿到的结果选择第一位负责人。知道该从哪里开始时，也可以直接调用专用命令。

| 想做什么 | 命令 | 应该得到什么 |
| --- | --- | --- |
| 首次接入或重新校准 | [`/ambition-setup`](skills/ambition-setup/SKILL.md) | 项目约束、验收入口和待核实项，不安装工具 |
| 把想法改写成委托 | [`/ambition-reframe`](skills/ambition-reframe/SKILL.md) | 可复制的提示，不执行原任务 |
| 接手陌生系统 | [`/ambition-discover`](skills/ambition-discover/SKILL.md) | 一条可追踪的业务路径、假设和待核实项 |
| 学一个领域的词汇、审问自己的水平、生成学习报告 | [`/ambition-learn`](skills/ambition-learn/SKILL.md) | 一次一个词并附来源、带证据的水平估计，以及自愿开启的学习账本 |
| 决定先做什么 | [`/ambition-plan`](skills/ambition-plan/SKILL.md) | 可验收的工作包、依赖与取舍 |
| 并行铺开多个 worker 做覆盖、候选竞速、轮番批评或独立验证汇总 | [`/ambition-swarm`](skills/ambition-swarm/SKILL.md) | 一份带逐片结果、排序后的发现和明确缺口的证据报告 |
| 交付功能 | [`/ambition-build`](skills/ambition-build/SKILL.md) | 能走通的用户路径与回归证据 |
| 修复故障 | [`/ambition-fix`](skills/ambition-fix/SKILL.md) | 复现、修复与回归测试 |
| 改进界面布局或排版，或打磨视觉与交互作品 | [`/ambition-design`](skills/ambition-design/SKILL.md) | 按委托交付隔离原型、打磨过的成品或实测过的交互 |
| 跨 Web、iOS、iPadOS、Android 手机与平板、桌面端做多角色 UI 审计，建立基线、点击记录与审阅索引 | [`/ambition-audit-ui`](skills/ambition-audit-ui/SKILL.md) | 分门别类的证据化审阅索引，以及修改前后的对照说明与未测项 |
| 为品牌、交互、动效、文案或可访问性等品味维度建立或修订带版本的基线 | [`/ambition-baseline`](skills/ambition-baseline/SKILL.md) | 含定义、规范、依据标识、承载物与修订历史的五层基线 |
| 从自己的数据训练、评估、校准并交付识别或预测模型，含基线迭代、新数据源、分组交叉验证、冻结盲测集与端侧预算 | [`/ambition-model`](skills/ambition-model/SKILL.md) | 可测试的建模 brief、冻结盲测集、分组验证证据、端侧预算报告，以及带未测项的模型包 |
| 提速、降本、缩小体积或优化 CI / 智能体工作流耗时 | [`/ambition-optimize`](skills/ambition-optimize/SKILL.md) | 同口径实测，以及保留或淘汰改动的理由 |
| 独立验收或审计测试价值 | [`/ambition-verify`](skills/ambition-verify/SKILL.md) | 反例和逐项结论 |
| 判断能否发布 | [`/ambition-deliver`](skills/ambition-deliver/SKILL.md) | 针对具体版本的结论、缺口和回退步骤 |
| 排查反复出现的问题或清理积压的 Issue / PR | [`/ambition-maintain`](skills/ambition-maintain/SKILL.md) | 一次巡检或复盘，不默认建立定时任务 |
| 收尾已完成的任务或审计 AI 垃圾代码 | [`/ambition-closeout`](skills/ambition-closeout/SKILL.md) | 只读检查残留、冗余和最值得保留的经验；不自动删除或写规则 |
| 暂停或接续工作 | [`/ambition-handoff`](skills/ambition-handoff/SKILL.md) | 可复制的交接单，或重新核实过的起点 |

## 野心协议

技能按 [Agent Skills 格式规范](https://agentskills.io/specification)组织，方便客户端发现和加载。**野心协议**约定技能如何协作。平时用自然语言就够了，不必背编号。

| 规则 | 实际怎么做 |
| --- | --- |
| 明确交付目标 | 说清谁要完成什么、有哪些证据、哪些不能动、什么结果算失败。 |
| 指定当前负责人 | 入口选择下一位负责人。并行任务各有独立的写入范围，由一位负责人整合复验。 |
| 遵守停止条件 | 授权排查不等于授权修复，判断能否发布不等于执行发布。 |
| 逐项给出证据 | 每项要求标记为**通过、失败或未验证**，注明版本、输入、实际观察和可重复的检查方法。 |
| 主动提出野心 | 在用户限制内指出最激进的可行版本——机制、估算、代价——未获授权时只提议不实施。野心级别（L0–L3，默认 L3）决定执行类任务展示得多大胆，任何级别都不降低证据标准。 |
| 让协议持续演进 | 共享契约与协议索引是高影响面核心，改动需至少两个技能受益并全量复验。先做行为不变的重构；护栏一票否决、由独立验收判定，取舍时同时看目标指标与整套适应度。评测按行为描述子归档，模型换代时刷新。 |
| 打开认知 | 普通任务里最多用一行 lexicon 指出下一个值得学的词。明确的学习请求一次教一个词，维护用户级账本，并给出带证据的曲线报告。 |

**可以提高证据标准，不能擅自扩大权限。** 直接调用专用技能也遵守[共用契约](skills/ambition/references/contract.md)。需要强制只读时，请同时使用客户端权限控制，提示词不是沙箱。

**野心随理解而生。** 对用户、项目和领域了解得越充分，越要在限制内追求最强的可行结果。每个执行类任务的报告末尾都有一行 ceiling：最激进的可行版本、机制、估算、代价和状态。[`/ambition-setup`](skills/ambition-setup/SKILL.md) 记录野心级别（默认 L3）、认可的方向和边界；[`/ambition`](skills/ambition/SKILL.md) 读取级别、传给专用技能，并根据你对提议的反应持续调整。

**词汇打开认知。** 当一个词能打开你的下一层时，执行报告末尾可以多一行 `Lexicon: <词> — <一句话>`；它不会把任务变成课堂。明确的学习请求——教我、审问我的水平、我学到了什么——交给 [`/ambition-learn`](skills/ambition-learn/SKILL.md)：它维护自愿开启的用户级账本和按领域的曲线，一次教一个词，为每个词注明来源，并生成一份野心学习报告。

团队需要复用同一流程时，`A` 指定职责，`P` 指定动作和停止点。例如 `A05 + P14` 表示检查是否发生回退，并给出逐项证据。`P03` 停在需求访谈，`P06` 停在成本方案评审。组合步骤不能绕过评审。详见[协议索引](skills/ambition/references/index.md)和[七步重构](skills/ambition/references/rebuild.md)。

```text
/ambition A05 + P14 对这次导出修复做零回退验收。每项结论都要有证据，只读。
/ambition 先暂停，给我一份能直接贴进新会话的交接单，不写文件。
```

接续时说明“只复核进度”还是“继续实施”。交接单记录过去的决定，不自动延续权限。

## 升级与回退

**通过 npx 安装**：先备份本地改动和锁文件。要更新当前项目中从 GitHub 安装的套件，运行：

```sh
npx skills update -p --source taliove/ambition-skills
```

如果来源是**本地仓库**，请使用原来的本地路径重新执行 `npx skills add`。`update` 不会刷新本地副本。回退时一起还原对应版本的技能文件和锁文件。

如需从 Claude Code **卸载**，使用 `skills-lock.json` 中记录的来源（本地安装请换成记录中的完整路径）：

```sh
npx skills remove taliove/ambition-skills -a claude-code
```

**通过离线套件安装**：

1. 停止并发写入，用旧套件核对现有安装。确认哪些目录属于这套技能，保留个人改动，将这些目录备份到 `.claude/skills/` 以外。不要移动整个 `.claude/`。
2. 将旧技能目录移出后，安装并检查新版。文件冲突或技能路径被重定向时，安装器会拒绝写入。若安装中断，先检查已写入的内容；一致的文件可以保留，重跑安装会补齐缺项。
3. 卸载只移出已确认属于套件的目录。回退时还原备份，用旧套件执行 `check`，再开新会话。

## 参与贡献

调整工作流时，请附上原始请求、预期负责人和停止点，以及修复前失败、修复后通过的证据。先对敏感信息脱敏。技能指令统一用英文编写，两份指南同步更新。安装验证请用临时项目，不要直接在团队业务仓库中试装。

只编辑 `kit.py` 同级的 [skills/](skills/)，不要改安装副本。源文件缺失时，恢复完整仓库或重新解压。新增技能时，同步更新[文件清单](kit.py)、入口链接和行为样例。

先用反例复现问题。修改技能后，将候选摘要与 [SHA256SUMS](SHA256SUMS) 对照，确认差异后更新清单，再跑全量测试。打包请指定**新路径**，已有文件不会被覆盖。

```sh
python3 -B pack.py --checksums
# Review and update SHA256SUMS before continuing.
python3 -B test_kit.py
python3 -B pack.py /tmp/ambition-team-new.zip
```

### 行为对照怎么跑

**每次发版都从 `/ambition` 测起。** 固定题覆盖中英混说、语音误转、临时改口和追问后分流。四个模型各用独立会话跑完，核对实际选路、追问次数和停止点。源仓库用 `python3 -B evals/baseline.py start "$TAG" "$WORK"` 按变更的 Skill 建立当轮题单（`--all` 跑全部基线，`--drawing` 加画面轮），收齐证据后用 `render "$WORK"` 更新双语对照图，再用 `check "$TAG"` 复核。详见源码中的 `evals/BASELINE.md`。图片的改善或持平只指同轮可核对的画面要求，不代表审美排名。

[路由验收题](evals/routes.md)只检查首站和停止点，不能代替真实执行。

**鹈鹕骑车：每轮抽一次，全员同题。** 运行 `python3 -I evals/pelican.py`，保存输出的 JSON。它随机组合嘴里叼的物品和自行车装饰，不调用模型。四个固定模型用 A–D 标识，真实映射仅保留在私有评测目录。四个模型各跑 `prompts.off` 和 `prompts.on`，共 8 次，唯一的题面差别是 `/ambition ` 前缀。重试沿用原题单；下一轮再抽。同版本可用 `--seed 42` 这样的参数重放。除了渲染，还要核对叼物和车饰是否画对。

对每道[行为题](evals/evals.json)，至少跑一对独立的新会话：

- **控制变量。** 在不加载本套件的空白项目中原样发送 `prompt`；在另一空白项目中安装并核验待测套件，发送 `/ambition ` 加同一段 `prompt`。保持宿主、模型、权限和预算一致，排除个人同名技能干扰。不要把评分规则或上一轮答案发给被测方。
- **回放访谈。** 有 `replies` 时，等模型提问再依次发送，每轮只发一条。跨技能累计问题数，不按消息数计，保留最后一次回复。
- **收集证据。** `files` 相对 `evals/`。每道带文件的题都将 `fixture/` 分别复制到两个新项目中，从各自副本运行，不能把上一题的修复带到下一题。安装与复制完成后、发题前记录项目文件清单和摘要，结束后对比新增、修改和删除。会话、工具记录和命令输出放在项目外。
- **隔离对照。** 在 Docker 中，每题每组各启一个新的非 root 容器，使用相同的镜像摘要、CPU、内存和时限。不挂载宿主机家目录或 Docker 套接字，不把凭据放进项目。原型题和交互讲解题需要浏览器。仅在技能组中用实际调用或文件读取记录核对首站 `owner`。选路和任务结果分别计分，不能仅凭回答正确就认定技能已执行。
- **逐项判定。** 记录题号、套件版本、宿主和模型。`expected_output` 是摘要，逐条对照 `assertions` 标记**通过、失败或未验证**并附证据。全部通过才算该次通过。修复题两边都要证明各自修复前失败、修复后通过，不能用基线会话代替旧版失败证据。

## 许可

本项目采用 [MIT + NO ANTHROPIC（MITNA-1.0）](LICENSE)，使用 [Token-Spark 版本](https://github.com/Token-Spark/mitna/blob/9add0fc203d2ca4a706b36efded06c577fea5f14/LICENSE)。这是源码可用许可证，不是标准 MIT，也不是 OSI 认可的开源许可证。第 2 条排除 Anthropic 及指定关联方，第 2(c) 条保留独立用户为自身而非 Anthropic 的目的选择工具的权利。复制或再分发时须保留许可声明和排除条款，具体以许可原文为准。
