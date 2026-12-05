---
title: "GoogleはなぜP-256をやめ、P-384を残すのか"
description: "楕円曲線暗号の終焉という噂より、具体的なセキュリティ方針のほうが多くを教えてくれる。"
lang: ja
slug: google-p256-p384-ja
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

2026年12月4日、Martin Shkreli は自身の Godel Terminal の情報として、P-256 が実用的に破られたとの主張や、匿名のテック企業CEOによる「近いうちに楕円曲線の解読が容易になる」という予測を伝えた。[OfficeChai は12月5日に P-256 と P = BQP の主張を報じた][rumor]。CEOの予測は投稿のスクリーンショットで確認できるが、元の投稿と情報源は独立に検証できていない。[先行する米政府声明][nsa]は既存の暗号技術に影響する発見を認めたが、噂の攻撃や数学的証明は確認していない。

## Googleが実際に変えるもの

12月3日、[Chromeのセキュリティチーム][chrome]は2027年3月15日から、P-256 を用いる認証局（CA）の鍵を信頼しない方針を発表した。これは方針の適用期限であり、攻撃の予測日ではない。[Google Trust Services][gts]は P-384 以上の中間鍵を配備するまで ECDSA 証明書の発行を一時停止する予定で、RSA の発行については即時の変更を発表していない。

P-384 も楕円曲線である。従来の古典的攻撃を前提とする[NISTの推定][nist]では、P-256 の安全強度は128ビット、P-384 は192ビットで、必要な計算量には約 2^64 倍の差がある。新しいアルゴリズムはこの関係を根本から変え得る。大きな曲線を移行期の選択肢として残すことは小さな曲線への懸念と矛盾しないが、小さな曲線がすべて破られたことも、大きな曲線が永続的に安全であることも証明しない。

## 何が判断を変えるのか

P = BQP が証明されれば、[Shorの結果][shor]から素因数分解や離散対数などの問題に古典的な多項式時間アルゴリズムが存在すると導ける。多項式時間は実用的な速度を意味しない。公開された証明は見つかっていない。

[ビットコイン][btc]と通常の[イーサリアム取引][eth]は P-256 ではなく secp256k1 を使う。P-256 固有の攻撃なら影響を受けない可能性がある。同程度の大きさの曲線に対する一般的な離散対数攻撃なら、特に公開鍵が露出している場合、所有権が危うくなる。認証局は鍵の種類を変えられるが、ブロックチェーンの移行には合意形成、ウォレットの対応、既存保有者の行動も必要だ。

最も重要な不足情報は、どの曲線が影響を受け、どれほどの計算コストが必要かについての信頼できる説明である。それまでは評価済みの暗号技術への移行を急ぎ、期限や匿名の主張、方針の変更を実証済みの解読と混同しないことだ。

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
