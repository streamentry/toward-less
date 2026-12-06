---
title: "業務を極めなくても、その知識を検証できるか"
description: "ゼロ知識証明に着想を得た、根拠がありテスト可能な仕様の提案。"
lang: ja
slug: verify-business-knowledge-ja
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

輸出入業務の自動化を任されたエンジニアには難題がある。業務全体を学ぶには時間がかかるが、不完全な仕様から実装を始めると高くつくことがある。専門家にならなくても、仕様が実装可能な状態か確かめられるだろうか。

## ゼロ知識証明から学ぶこと

[ゴールドワッサー、ミカリ、ラコフの1989年の論文][zk]では、ゼロ知識証明は、ある形式的命題が真であること以外の知識を伝えずに、その真偽を確立する。この類比は有用だ。主張を検証することと、その主張を発見することは別の仕事になりうる。

しかし業務要件は、合意された形式モデルを持つ数学的命題ではない。整合性の取れた文書でも、レビュー担当者全員が知らない税関上の例外を見落としうる。文書そのものを調べるだけでは、業務全体を網羅しているとは確定できない。

## 根拠を伴う仕様

引き渡し時の契約を考えてみよう。実装前に各業務フローが備えるべきものは次のとおりだ。

- 限定された範囲、担当者の役割、入力、出力、状態遷移。例外も含む。
- 明示された規則と出典、責任者、未解決の前提の記録。
- 期待結果が明確な受け入れテスト。失敗する場合も含む。
- 独立した根拠：代表的な過去の取引、権威ある規則、専門家による確認。

エンジニアは整合性とテスト可能性を確認し、業務責任者はモデルを現実と照合する。[NASAのシステムエンジニアリング・ハンドブック第2.4節][nasa]にも同様の区別がある。verificationは要件への適合を、validationは意図された用途への適合性を確かめる。

## 実験

出荷承認など、小さな業務フローを一つ選ぶ。専門家から事例を集め、一部の過去の事例を独立テスト用に確保する。技術チームは契約に従って実装し、確保した事例と結果を比較し、差異を専門家と調べる。合格はその範囲内での根拠であり、普遍的な完全性の証明ではない。

これは提案であって、暗号学的な保証ではない。エンジニアには、前提を問い直し、危険な挙動を見抜くための知識がなお必要だ。AIがコーディングの労力を減らすにつれ、暗黙の業務知識を根拠のあるテスト可能な仕様に変換する能力が、ますます希少になるかもしれない。目標はゼロ知識ではなく、必要最小限の知識である。

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
