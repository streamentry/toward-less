---
title: "如果 P = BQP，究竟什么会被攻破？"
description: "区分数学传闻、真实的安全警告与有关模拟世界的不当推论。"
lang: zh
slug: p-bqp-cryptography-simulation-zh
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

2026 年 12 月 4 日，埃隆·马斯克提出，如果我们生活在模拟世界里，量子计算机就不会优于经典计算机。他回复的讨论涉及 MIT 已证明 P = BQP 的未经证实的传闻。核查时无法访问 X 原帖，但公开镜像显示了该回复。

## 已确认的事实

12 月 2 日，ONCD、NSA 和 CISA 宣布，前沿 AI 企业披露了一些影响现有密码系统的发现。三方评估认为，这些发现尚未构成立即且广泛的威胁。NSA 另行敦促国家安全系统加快迁移至后量子密码。两份公告均未确认 P = BQP 的证明，也没有确认 RSA 或 ECC 被攻破。截至 12 月 5 日，未找到该等式的公开证明。

## 等式意味着什么

P 是经典确定性计算机可在多项式时间内解决的判定问题类，BQP 则允许有界错误的量子计算。如果 P = BQP，就存在多项式时间的经典整数分解和离散对数算法，可通过 Shor 1995 年研究的问题的判定版本得到。RSA、椭圆曲线密码和传统 Diffie–Hellman 的困难性假设将在渐近意义上失效。但多项式时间并不一定实用；n^100 步在真实密钥长度下仍可能毫无用处。

这一等式不推出 P = NP，不会自动攻破 AES 或基于格的后量子密码，也不证明所有量子采样任务都能被经典计算高效模拟。它削弱的是判定问题上的量子加速论据，而非消除量子硬件的一切用途。

## 模拟并非解释

外部经典计算机可以耗费巨大资源模拟量子宇宙。宇宙内部的量子计算机仍可能比内部的经典计算机更快。外部模拟器本身也可能是量子的，或者遵循不同的物理规律。马斯克的直觉需要对模拟器的资源及其与内部计算的关系作额外假设。

无论 P = BQP 还是其否定，都不能判定我们是否生活在模拟世界中。

## 实际行动

AI 可能不必解决这些复杂性问题或等待大型量子计算机，就找到更快的经典密码分析算法。这使迁移更加紧迫，而非值得恐慌。应梳理密码依赖，保护长期秘密，并按照 NIST 的 ML-KEM、ML-DSA、SLH-DSA 等经过评估的标准规划升级。它们也无法保证抵御未来的一切发现。依据已确认的警告行动，对传闻暂缓判断。

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
