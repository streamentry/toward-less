---
title: "RSAが破られたら、過去の秘密は誰に読まれるのか"
description: "過去の秘密が露出するかどうかは、使われたプロトコルと保存されたデータに左右される。"
lang: ja
slug: when-rsa-breaks-ja
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

今日傍受された外交電報は明日には価値を失うかもしれないし、十年後の交渉を左右するかもしれない。RSAが実用的に破られたら、その電報は読めるのだろうか。**暗号鍵をどのように確立したかによる。**

## 万能の鍵ではない

RSAで鍵を配送する旧式のTLS接続や、RSA鍵で暗号化されたメールは、必要な暗号文が保存されていれば露出する可能性がある。TLS 1.3はRSAによる鍵配送を廃止した。RSA署名だけが破られても、一時的な楕円曲線Diffie–Hellman（ECDHE）で確立した過去のセッション鍵は復元できないが、認証や電子署名は脅かされる。

Shorのアルゴリズムを実行できる十分強力な量子コンピューターは、RSAと従来の楕円曲線暗号の双方を脅かす。独立して保護された鍵を用いるAES-256は同じ仕組みでは破られない。ただしAES-256を使うだけでシステム全体が安全になるわけではなく、鍵の確立方法が重要だ。

## 沈黙の価値

ある国家が秘密裏にこの突破を実現すれば、情報活動上の優位を得る可能性がある。公開すれば競争相手の移行を促すため、秘密にするのは合理的かもしれない。これは動機についての仮説であり、実現した国家が存在する証拠ではない。

NISTはこの遡及的リスクを「今収集し、後で解読する」と呼ぶ。2024年の標準には鍵確立用のML-KEM、署名用のML-DSAとSLH-DSAがある。量子攻撃への耐性を目指すもので、将来のあらゆる発見に対する保証ではない。

実務上の問いは、情報を何年間秘密にする必要があり、脆弱な暗号の置き換えにどれだけ時間がかかるかだ。依存関係を洗い出し、長期にわたる秘密を優先すべきである。

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
