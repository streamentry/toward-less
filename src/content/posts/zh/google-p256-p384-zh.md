---
title: "为什么谷歌弃用 P-256，却保留 P-384？"
description: "具体的安全政策比椭圆曲线密码学即将崩溃的传闻更有参考价值。"
lang: zh
slug: google-p256-p384-zh
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

2026年12月4日，Martin Shkreli 转述了其 Godel Terminal 的消息，包括 P-256 已遭实用攻击，以及一位未具名科技公司 CEO 预测椭圆曲线很快就会变得容易破解。[OfficeChai 于12月5日报道了 P-256 和 P = BQP 的说法][rumor]。CEO 的预测见于 Shkreli 帖文截图，原帖及其消息来源未能独立核实。[此前美国政府的声明][nsa]确认有发现影响现有密码技术，但并未确认传闻中的攻击或数学证明。

## 看谷歌实际改变了什么

12月3日，[Chrome 安全团队][chrome]宣布计划自2027年3月15日起停止信任使用 P-256 的证书颁发机构（CA）密钥。这是政策期限，不是预测的攻击日期。[Google Trust Services][gts]计划暂停签发 ECDSA 证书，直至部署 P-384 或更强的中间 CA 密钥；并未宣布立即改变 RSA 证书签发。

P-384 同样是椭圆曲线。按照传统经典攻击模型，[NIST 的估计][nist]认为 P-256 的安全强度为128位，P-384 为192位，估计所需计算量相差约 2^64 倍。新算法可能彻底改变这一比例。暂时保留较大的曲线，与担忧较小曲线的安全性并不矛盾，但这既不能证明所有较小曲线已被攻破，也不能保证较大曲线永远安全。

## 什么证据会改变判断？

如果 P = BQP 得到证明，结合[Shor 的结果][shor]，整数分解和离散对数等问题将存在经典多项式时间算法。但多项式时间不等于实用速度。目前未找到公开证明。

[比特币][btc]及普通[以太坊交易][eth]使用 secp256k1，而非 P-256。仅针对 P-256 的攻击可能不会影响它们。若存在针对类似大小曲线的通用离散对数攻击，所有权可能受到威胁，特别是公钥已经公开的情况。证书颁发机构可以更换密钥类型；区块链迁移还需要共识、钱包支持和现有持有者的行动。

最重要的缺失证据是可信地确定哪些曲线受到影响，以及攻击需要多少计算资源。在此之前，应加快采用经过评估的密码技术，但不能把政策期限、匿名消息或政策变化当成已证实的破解。

---

- [Chrome Security Team, Keeping HTTPS Connections Safe in Chrome, 3 December 2026][chrome]
- [Google Trust Services, December 2026 – Issuing CA Defaults and Cryptographic Updates, 3 December 2026][gts]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026][nsa]
- [OfficeChai Team, Martin Shkreli Claims OpenAI Has Disclosed A P=BQP Result To US Intelligence, Says P-256 Curve Has A “Practical Break”, 5 December 2026][rumor]
- [Elaine Barker, NIST SP 800-57 Part 1 Rev. 5, Recommendation for Key Management, May 2020][nist]
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995][shor]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, 19 January 2020][btc]
- [Ethereum documentation, Transactions][eth]

[chrome]: https://blog.google/security/keeping-https-connections-safe-in-chrome/
[gts]: https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults
[nsa]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[rumor]: https://officechai.com/ai/martin-shkreli-claims-openai-has-disclosed-a-pbqp-result-to-us-intelligence-says-p-256-curve-has-a-practical-break/
[nist]: https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
[shor]: https://arxiv.org/abs/quant-ph/9508027
[btc]: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
[eth]: https://ethereum.org/developers/docs/transactions/
