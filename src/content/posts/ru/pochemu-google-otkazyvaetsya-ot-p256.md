---
title: "Почему Google отказывается от P-256, но сохраняет P-384"
description: "Конкретная политика безопасности информативнее слухов о конце криптографии на эллиптических кривых."
lang: ru
slug: pochemu-google-otkazyvaetsya-ot-p256
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

4 декабря 2026 года Мартин Шкрели передал утверждения своего Godel Terminal: P-256 практически взломана, а неназванный руководитель технологической компании ожидает, что эллиптические кривые вскоре станет легко взламывать. [OfficeChai сообщил об утверждениях относительно P-256 и P = BQP 5 декабря][rumor]. Прогноз руководителя виден на скриншоте публикации; оригинал и источник независимо проверить не удалось. [Более раннее заявление правительства США][nsa] подтверждает открытия, затрагивающие существующую криптографию, но не упоминаемые в слухах атаку или математическое доказательство.

## Что действительно меняет Google

3 декабря [команда безопасности Chrome][chrome] объявила о намерении с 15 марта 2027 года перестать доверять ключам центров сертификации (CA), использующим P-256. Это срок реализации политики, а не предполагаемая дата атаки. [Google Trust Services][gts] планирует приостановить выпуск ECDSA-сертификатов до внедрения промежуточных ключей P-384 или более стойких; немедленных изменений выпуска RSA не объявлено.

P-384 — тоже эллиптическая кривая. При известных классических атаках [оценки NIST][nist] дают P-256 стойкость 128 бит, а P-384 — 192 бита. Разница в оценочном объёме вычислений составляет примерно 2^64 раз. Новый алгоритм может полностью изменить это соотношение. Временное сохранение большей кривой согласуется с опасениями по поводу меньших, но не доказывает ни взлома всех малых кривых, ни бессрочной безопасности больших.

## Какие доказательства изменят оценку?

Доказательство P = BQP означало бы, согласно [результату Шора][shor], существование классических полиномиальных алгоритмов для факторизации, дискретных логарифмов и других задач. Полиномиальное время не означает практической скорости. Публичного доказательства не найдено.

[Биткоин][btc] и обычные [транзакции Ethereum][eth] используют secp256k1, а не P-256. Атака, специфичная для P-256, может их не затронуть. Общая атака на дискретные логарифмы кривых сопоставимого размера способна угрожать праву распоряжаться активами, особенно при раскрытых открытых ключах. Центры сертификации могут сменить тип ключей; миграция блокчейна требует также консенсуса, поддержки кошельков и действий нынешних владельцев.

Важнейшее недостающее свидетельство — надёжное описание затронутых кривых и вычислительных затрат. Пока его нет, стоит ускорить переход на оценённую криптографию, не принимая срок, анонимное утверждение или смену политики за доказанный взлом.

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
