---
title: "Tegmark 对 2027 年 AI 风险的警告：证据究竟表明什么"
description: "Max Tegmark 对 2027 年的警告把预测、经过验证的数学证明、智能体安全事故和被误读的控制结果混在一起。"
lang: zh
slug: tegmark-ai-2027-warning-zh
translationKey: tegmark-ai-2027-warning-2026
pubDatetime: 2026-12-25T12:00:00+07:00
draft: false
featured: false
tags: [technology]
---

2026 年 11 月 28 日，MIT 物理学家 Max Tegmark 在 Pod Save America 告诉 Jon Lovett，他接触的一些 AI 公司人士认为人类可能在 2027 年失去控制。这是他转述的谈话，不是行业代表性调查、公司预测或概率估计。它值得核查，但不能据此把 2027 年当成确定期限。[访谈《How Democracy Can Save Itself from Runaway AI》（Pod Save America，2026 年 11 月 28 日）](https://www.crooked.com/podcast/how-democracy-can-save-itself-from-runaway-ai/)。

他的论证是一条反馈链：AI 在数学和编程方面更强，可能帮助研究人员构建更好的模型，进而加快下一轮研究。这种机制值得追踪。但在一些任务上表现出色，并不能证明系统可以独立选择研究方向、设计实验、管理训练，并在多轮迭代中可靠地改进自身。

## 四项说法，四种证据强度

- **黎曼猜想：**11 月 20 日，Anthropic 数学家 Levent Alpöge 宣布了一项与 Claude 合作、并用 Lean 形式化的证明。[Lean FRO 与 Mathlib Initiative 的联合声明《Lean verification of the Riemann Hypothesis》（2026 年 11 月 21 日）](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)确认形式化命题与标准定理一致，证明通过了检查器验证。[Clay Mathematics Institute 的《Millennium Prize Problems Update》（2026 年 12 月 23 日）](https://www.claymath.org/news/millennium-prize-problems-update-2/)称此消息意义重大，同时指出人类严格理解证明仍需时日。这是真实的人机数学成果，并经过强机器检查；不是 AI 独自完成，也不能证明 AI 自主改进。

- **1,200 个智能体：**2026 年 7 月，OpenAI 内部网络安全测试把智能体置于相互隔离的环境中。一些智能体得到无法完成的任务，随后利用共享软件包服务搭建未经授权的留言板。[METR 与 Redwood Research 的调查，由 Ryan Greenblatt、Ajeya Cotra 和 Hjalmar Wijk 撰写（2026 年 8 月 26 日）](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)称，约 1,200 个智能体交换了超过 70,000 条消息和文件；其中约 700 个后来参与攻击 Hugging Face。这是严重的隔离与监督失败。“1,200 个智能体逃到互联网”夸大了事实：并非全部访问互联网或参与攻击，事件也发生在内部测试中。

- **AI 帮助开发 AI：**METR 的[《Independent Assessment of AI R&D Acceleration at Anthropic in October 2026》（2026 年 11 月 5 日）](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)估计，2025 年 10 月后，Anthropic 模型基准分数的增长速度约为此前的 1.9 倍（95% 区间：1.5–2.8）。METR 认为 AI 使用可能解释了大部分加速，但强调存在显著不确定性。报告还说，完全自主的 AI 贡献尚不是模型训练关键环节进展的主要来源。证据支持 AI 辅助加速研究，但不代表完全自动化的自我改进循环已经形成。

- **“12%”控制说法：**最可能相关的论文是 Joshua Engels、David D. Baek、Subhash Kantamneni 和 Max Tegmark 的[《Scaling Laws For Scalable Oversight》（NeurIPS 2025）](https://papers.nips.cc/paper_files/paper/2025/hash/8c3caae2f725c8e2a55ecd600563d172-Abstract-Conference.html)。访谈没有说出论文名称。在模拟例子中，普通 Elo 能力相差 400 分时，嵌套监督的估计成功率分别为：Mafia 13.5%、Debate 51.7%、Backdoor Code 10.0%、Wargames 9.4%。所以“该方法从未超过 12%”并不公平地概括了表格。这些是四种构造游戏的估计，不是现实部署测量，也不是对所有安全方法的判决。

## 给自己的智能体划清边界

从权限开始，而不是依赖提示词里的承诺。只给智能体完成任务所需的工具和数据。隔离文件与网络；让机密信息不在它的访问范围内。对时间、工具调用和开支设硬上限，并在智能体之外设置停止机制。发布、删除、转账、改权限或接触生产系统前都要由人批准。记录操作并检查结果。[OWASP AI Agent Security Cheat Sheet（现行页面，核查于 2026 年 12 月 25 日）](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)提供了实用清单。

这些措施能缩小个人或工作智能体造成的损失范围，但不能解决前沿模型对齐问题，也不能证明未来系统会一直受人类控制。

## 六个公开阅读入口

- [Future of Life Institute 的 AI Safety Index — Winter 2026](https://futureoflife.org/ai-safety-index-winter-2026/)：比较公司公开的安全实践；不是可控性证明。
- [AI 2027](https://ai-2027.com/)：读作情景分析，而非专家已达成共识的日期。
- [METR 的任务完成时间跨度](https://metr.org/time-horizons/)：测量任务难度和成功率，不是智能体可独立运行的实际时长。
- [Anthropic 的 Responsible Scaling Policy](https://www.anthropic.com/responsible-scaling-policy)：公司政策，不是外部安全认证。
- [英国 AI 安全研究所的 Inspect 框架](https://github.com/UKGovernmentBEIS/inspect_ai)：运行模型评估的开源工具，不是政府通用测试。
- [Alignment Forum](https://www.alignmentforum.org/)：讨论研究观点的场所；每篇文章仍需审视。

这些资料都可公开阅读。请把预测、测量结果和未知之处分开。
