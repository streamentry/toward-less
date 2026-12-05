---
title: "800 BTCが17年ぶりに動いたとき、何が分かるのか"
description: "AIによる暗号技術への警告、休眠ビットコイン、有効な署名と正当な所有権の違い。"
lang: ja
slug: old-bitcoin-moves-ja
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

2026年12月3日の[Galaxy Research（@glxyresearch）][g]の投稿とされるスクリーンショットによると、2009年12月と2010年1月に得られた採掘報酬16件（各50 BTC）が初めて移転された。合計800 BTC、報告時の価格で約4,700万ドル。約17年間動いていなかった。数値は画像に基づくもので、元のスレッドにはアクセスできず、取引も独立に再検証していない。 [Crypto.news][c]と[Decrypt][d]もGalaxyの分析を引用して、この移転を報じている。

## 警告は事実だが、暗号の破綻は未確認

12月2日、[ONCD、NSA、CISA][n]はAIを活用した発見が既存の暗号技術に影響すると認めた一方、直ちに広範な脅威になるとは評価していない。[テクノロジー企業8社][o]は耐量子暗号標準への移行加速を支持した。

同日、暗号研究者の[Filippo Valsorda][v]は256ビット楕円曲線の弱点を疑った。これは解釈であり、公表された攻撃ではない。[2022年4月のRFC 9151][r]を見ると、一部のより強いパラメータは何年も前から優先されていた。

## なぜ所有権が危うくなるのか

ビットコインの[ECDSA署名とSchnorr署名][b]はいずれもsecp256k1を使う。この曲線で秘密鍵の復元が実用化されれば、公開済みの公開鍵がリスクになる。イーサリアムもアカウント署名に同様のリスクを抱える。関連する曲線に影響が及べば、バリデータの署名や一部の証明も脆弱になり得る。採掘や発行上限が自動的に破綻するわけではない。

ビットコインの[BIP 360][p]はまだ草案で、完全な耐量子対策ではない。11月23日、[Ethereum FoundationのKev Wedderburn][e]はハッシュベースの署名とコミットメントへの計画を説明した。

## 移転からは分からないこと

警告を受けた所有者が保管方法を変えた可能性がある。別の動機も考えられる。5月に[GalaxyのAlex Thorn][t]は、休眠中の39,069アドレスの所有権を求めるニューヨークの訴訟を報告した。今回の16件が対象かどうかは未確認である。 両報道によれば、16件の送金元アドレスはすべて訴訟の対象だった。共通する採掘の履歴や新しいP2WSHアドレスへの移転は、計画的な保管先の変更と整合するが、それを証明するものではない。

有効な取引から、署名者が元の所有者か、窃盗犯か、政府かは分からない。国家が秘密の能力を持つ可能性はあるが、この件に国家が関与した証拠はない。

独立した秘密鍵復元の実証や、無関係な複数の所有者から確認された不正送金があれば評価は変わる。それまでは警告を重く受け止め、偶然の一致を証拠とみなさないことだ。移行は実用的な攻撃が可能になる前に進める必要がある。その後は、同じ署名が所有者にも攻撃者にもなり得るからだ。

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
