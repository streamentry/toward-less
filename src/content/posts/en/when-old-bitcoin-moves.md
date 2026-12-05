---
title: "When 800 Old Bitcoin Move, What Do We Really Know?"
description: "An AI cryptography warning, dormant Bitcoin, and the difference between a valid signature and a rightful owner."
lang: en
slug: when-old-bitcoin-moves
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

On December 3, 2026, [Galaxy Research (@glxyresearch)][g] reportedly said that sixteen 50-BTC mining rewards from December 2009 and January 2010 had moved for the first time: 800 BTC, worth roughly $47 million at the reported price. They had been dormant for nearly seventeen years. These figures come from a screenshot of the post; the original thread was inaccessible and the transactions have not been independently reconstructed. [Crypto.news][c] and [Decrypt][d] also reported the movement, citing Galaxy's analysis.

## A real warning, an unproven break

On December 2, [ONCD, NSA and CISA][n] confirmed AI-assisted discoveries affecting existing cryptography, while saying they did not constitute an immediate, widespread threat. [Eight technology companies][o] backed an accelerated transition to post-quantum standards.

Cryptographer [Filippo Valsorda, writing that day][v], suspects a weakness in 256-bit elliptic curves. That is an interpretation, not a disclosed attack. [RFC 9151, April 2022][r], shows that some of the stronger parameters were already preferred years ago.

## Why ownership is at stake

Bitcoin's [ECDSA and Schnorr signatures][b] use secp256k1. If private-key recovery became practical on that curve, exposed public keys could become liabilities. Ethereum shares the account-signature risk; if related curves are affected, validator signatures and some proofs could also be vulnerable. Mining and supply limits would not automatically break.

Bitcoin's [BIP 360][p] is still a draft, not complete post-quantum protection. On November 23, [Kev Wedderburn of the Ethereum Foundation][e] described plans for hash-based signatures and commitments.

## What the movement cannot tell us

An owner could be changing custody in response to the warning. There is another possible motive: in May, [Galaxy's Alex Thorn][t] documented a New York lawsuit claiming 39,069 dormant addresses. Whether these sixteen rewards were included is unverified here. Both reports say all sixteen source addresses were named in the lawsuit. The reported common mining history and transfers to fresh P2WSH addresses are consistent with coordinated custody migration, not proof of it.

A valid transaction cannot reveal whether its signer is the original owner, a thief or a government. A secret state capability is conceivable; there is no evidence here of state involvement.

Independent key-recovery demonstrations or confirmed unauthorized spends from unrelated owners would change the assessment. Until then, take the warning seriously without treating a coincidence as proof. Migration must precede a practical break: after it, the same signature may represent either the owner or an attacker.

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
