---
title: "Когда 800 старых биткоинов приходят в движение, что мы действительно знаем?"
description: "Предупреждение об ИИ и криптографии, спящие биткоины и различие между действительной подписью и законным владением."
lang: ru
slug: old-bitcoin-moves-ru
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Согласно скриншоту публикации [Galaxy Research (@glxyresearch)][g] от 3 декабря 2026 года, шестнадцать наград за майнинг по 50 BTC, полученных в декабре 2009-го и январе 2010-го, были впервые перемещены: 800 BTC, около 47 млн долларов по указанной цене. Монеты не двигались почти семнадцать лет. Цифры взяты со скриншота; исходная ветка недоступна, а транзакции не были независимо реконструированы. [Crypto.news][c] и [Decrypt][d] также сообщили о переводах со ссылкой на анализ Galaxy.

## Предупреждение реально, взлом не доказан

2 декабря [ONCD, NSA и CISA][n] подтвердили открытия с помощью ИИ, затрагивающие существующую криптографию, но не сочли их непосредственной и массовой угрозой. [Восемь технологических компаний][o] поддержали ускоренный переход к постквантовым стандартам.

В тот же день криптограф [Филиппо Вальсорда][v] предположил наличие слабости у 256-битных эллиптических кривых. Это интерпретация, а не раскрытая атака. [RFC 9151 за апрель 2022 года][r] показывает, что более стойкие параметры в ряде случаев предпочитались уже много лет назад.

## Почему владение оказывается под угрозой

В биткоине [подписи ECDSA и Шнорра][b] используют secp256k1. Если восстановление закрытых ключей на этой кривой станет практически осуществимым, раскрытые открытые ключи превратятся в источник риска. Ethereum подвержен той же угрозе для подписей аккаунтов; если пострадают родственные кривые, уязвимыми могут оказаться подписи валидаторов и некоторые доказательства. Майнинг и предел эмиссии не будут автоматически нарушены.

Биткоин-предложение [BIP 360][p] всё ещё является черновиком, а не полноценной постквантовой защитой. 23 ноября [Кев Уэддербёрн из Ethereum Foundation][e] описал планы внедрения подписей и криптографических обязательств на основе хешей.

## Чего перемещение не сообщает

Владелец мог изменить способ хранения в ответ на предупреждение. Есть и другой возможный мотив: в мае [Алекс Торн из Galaxy][t] описал иск в Нью-Йорке о признании права собственности на 39 069 неактивных адресов. Входили ли в этот список шестнадцать наград, здесь не проверено. По данным обоих изданий, все шестнадцать исходных адресов фигурировали в иске. Связанная история майнинга и переводы на новые адреса P2WSH согласуются с версией о скоординированной смене способа хранения, но не доказывают её.

Действительная транзакция не раскрывает, кто подписал её: первоначальный владелец, вор или государство. Тайная государственная возможность мыслима, но доказательств участия государства здесь нет.

Независимые демонстрации восстановления ключей или подтверждённые несанкционированные траты у не связанных между собой владельцев изменили бы оценку. Пока следует воспринимать предупреждение серьёзно, не принимая совпадение за доказательство. Миграция должна предшествовать практическому взлому: после него одна и та же подпись может представлять как владельца, так и атакующего.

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
