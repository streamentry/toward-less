---
title: "800枚沉睡多年的比特币转移了，我们究竟知道什么？"
description: "AI密码学预警、长期未动的比特币，以及有效签名与合法所有权之间的区别。"
lang: zh
slug: old-bitcoin-moves-zh
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

据[Galaxy Research（@glxyresearch）][g]于2026年12月3日发布的帖文截图，2009年12月和2010年1月挖出的16笔区块奖励首次发生转移，每笔50 BTC，共800 BTC，按报道价格约值4700万美元。这些币已近17年未动。数字来自截图；原帖串无法访问，也未独立重建这些链上交易。 [Crypto.news][c]和[Decrypt][d]也援引Galaxy的分析报道了这些转账。

## 警告确有其事，破解尚未证实

12月2日，[ONCD、NSA和CISA][n]确认AI辅助发现影响了现有密码系统，但认为尚未造成即时、广泛的威胁。[八家科技公司][o]支持加速迁移至后量子密码标准。

密码学家[Filippo Valsorda在当天的文章中][v]推测256位椭圆曲线可能存在弱点。这是解读，并非已经公开的攻击方法。[2022年4月的RFC 9151][r]表明，多年前就已优先采用某些更强的参数。

## 为什么所有权面临风险

比特币的[ECDSA和Schnorr签名][b]均使用secp256k1。如果从该曲线的公钥恢复私钥变得可行，已公开的公钥就会带来风险。以太坊同样面临账户签名风险；若相关曲线也受到影响，验证者签名和某些证明可能受损。挖矿机制与供应上限不会因此自动失效。

比特币的[BIP 360][p]仍是草案，并非完整的后量子防护方案。11月23日，[以太坊基金会的Kev Wedderburn][e]介绍了基于哈希的签名和承诺方案。

## 转账无法告诉我们什么

持有人可能因警告而调整托管方式。还有另一种可能动机：5月，[Galaxy的Alex Thorn][t]记录了纽约一宗试图取得39,069个长期未动地址所有权的诉讼。尚未核实这16笔奖励是否在其中。 两家媒体均称16个来源地址都列在诉讼中。报道中的共同挖矿历史和转入新P2WSH地址的做法，与协调进行托管迁移的解释相符，但并不能证明这一解释。

有效交易无法揭示签名者究竟是原持有人、窃贼还是政府。国家可能拥有秘密能力，但这里没有国家参与的证据。

独立的私钥恢复演示，或多个互不相关持有人确认未经授权的转账，才会改变判断。在此之前，应认真对待警告，却不能把时间上的巧合当作证明。迁移必须赶在实际破解之前完成：一旦破解，同一种有效签名可能出自持有人，也可能出自攻击者。

---

- [Galaxy Research (@glxyresearch), “In the early hours of Dec. 3,” December 3, 2026 (X status 2128485074375238082)][g]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, December 2, 2026][n]
- [OpenAI et al., Joint Statement on Transition to Post-Quantum Cryptography, December 2, 2026][o]
- [Filippo Valsorda, What to Make of the NSA Advisory, December 2, 2026][v]
- [D. Cooley, RFC 9151, April 2022][r]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, January 19, 2020][b]
- [Hunter Beast, Ethan Heilman and Isabel Foxen Duke, BIP 360: Pay-to-Merkle-Root (P2MR), draft assigned December 18, 2024][p]
- [Kev Wedderburn, PQAI #0: Preparing Ethereum for a Post-Quantum, Post-AI World, November 23, 2026][e]
- [Alex Thorn, ‘Salomon Brothers’ Client Sues to Claim Legal Ownership of Satoshi’s Coins, May 27, 2026][t]
- [Lawrence Mondal, Bitcoin dormancy record falls as $47M in BTC moves after nearly 17 years, Crypto.news, December 3, 2026][c]
- [Jose Antonio Lanz, Satoshi-Era Bitcoin Stirs: Oldest-Ever Dormant Coins Move as Market Panics, Decrypt, December 3, 2026][d]


[g]: https://x.com/glxyresearch/status/2128485074375238082
[n]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[o]: https://openai.com/index/joint-statement-post-quantum-cryptography/
[v]: https://words.filippo.io/nsa-advisory/
[r]: https://www.rfc-editor.org/rfc/rfc9151.html
[b]: https://bips.dev/340/
[p]: https://bips.dev/360/
[e]: https://blog.ethereum.org/en/2026/11/23/pqai-0
[t]: https://www.galaxy.com/insights/research/satoshi-bitcoin-salomon-brothers-patoshi-abandoned-property-new-york-noah-doe-lawsuit

[c]: https://crypto.news/bitcoin-dormancy-record-800-btc/
[d]: https://decrypt.co/384507/satoshi-era-bitcoin-stirs-oldest-ever-dormant-coins-move
