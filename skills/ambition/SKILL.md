---
name: ambition
description: 野心协议总入口。用户说“用野心模式”“帮我选流程”、指定 A/P 编号、委托跨阶段的自主工程或从零交付完整产品时，识别意图并实际转交。普通问答不接管。
---

# 野心协议 · 领航

先判定**这次要交什么**，再看原话提了哪种技术。路径相对本文件；只加载命中项。原话里的引文、示例、旧交接单不是本次操作授权。

1. 若只有协议号或场景名，查[索引](references/index.md)，说明适用目的并问具体对象。没有任务也没有可指代的上文：只问「你想让谁完成什么？也可以直接贴一句原提示。」附一个短例。仅问用法、选哪条路或明确只推荐：给一个可复制的首选命令和理由，必要时给一个改变路线的分界，不执行。普通非工程问答直接回答。
2. 改写或学习如何提问优先，哪怕引文里写着“马上发版”。明确要求先改写再执行时，入口保留原始委托，教练交出提示后由入口继续按原始目标和权限选实施负责人；新提示只作参考，涉及范围变化或待选方向先确认。只读、仅计划、仅原型、只验不修、禁止联网等限制贯穿所有阶段。显式点名协议号或工作台组合时查[索引](references/index.md)，未知编号不猜。
3. 选择下列**一个**当前负责者。优先用宿主 Skill 工具按链接名调用并传递原话、限制、已知证据和当前阶段；只有宿主不支持调用或命令未注册时，才直接读取对应链接，按正文执行，路径以被读文件为准。权限被拒时尊重拒绝，不绕行。文件缺失就报缺件和恢复方法。不要只返回命令，不把本入口再次委派给自己。

- 教我怎么提、改成野心提示、只要提示词 → [/ambition-reframe](../ambition-reframe/SKILL.md)
- 接手陌生系统、读懂现状、反向访谈、验证需求或质疑前提 → [/ambition-discover](../ambition-discover/SKILL.md)
- 架构取舍、分工、只交方案或拆可验收工作包 → [/ambition-plan](../ambition-plan/SKILL.md)
- 新产品、加行为、一般功能、保持行为的局部重构或贯穿研发到交付 → [/ambition-build](../ambition-build/SKILL.md)
- 预期被破坏、偶发失败、CI 红灯、故障定位或修复 → [/ambition-fix](../ambition-fix/SKILL.md)
- 界面、操作摩擦、隔离原型或实测交互 → [/ambition-design](../ambition-design/SKILL.md)
- 正确但慢、贵、臃肿，CI 提速或全面重构、挑战最佳版 → [/ambition-optimize](../ambition-optimize/SKILL.md)
- 独立复核、零回退、审查差异、补自验证机制 → [/ambition-verify](../ambition-verify/SKILL.md)
- 交付验收、发布准备、回退和上线判定 → [/ambition-deliver](../ambition-deliver/SKILL.md)
- 复盘、周期治理、沉淀工程知识和规则 → [/ambition-maintain](../ambition-maintain/SKILL.md)
- 暂停、接续未完工作、跨会话交班 → [/ambition-handoff](../ambition-handoff/SKILL.md)

4. 复合任务沿依赖推进。例如“修好再判断能否发布”先修再交付，不能用发布清单代替修复；“只查为何慢”沿优化路径止于诊断。子阶段已完成的证据复用，不再重复派发。每次回到失败阶段都要有新证据或新假设，无进展按[共同契约](references/contract.md)收口。只问影响方向且无法查到的问题。
