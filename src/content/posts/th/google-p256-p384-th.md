---
title: "ทำไม Google เลิกใช้ P-256 แต่ยังคง P-384"
description: "นโยบายความปลอดภัยที่เป็นรูปธรรมให้หลักฐานดีกว่าข่าวลือเรื่องการสิ้นสุดของวิทยาการเข้ารหัสด้วยเส้นโค้งวงรี"
lang: th
slug: google-p256-p384-th
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

วันที่ 4 ธันวาคม 2026 Martin Shkreli เผยแพร่คำกล่าวอ้างจาก Godel Terminal ของเขาว่า P-256 ถูกเจาะได้จริง และมีซีอีโอบริษัทเทคโนโลยีที่ไม่เปิดเผยชื่อคาดว่าอีกไม่นานเส้นโค้งวงรีจะถูกเจาะได้ง่าย [OfficeChai รายงานคำกล่าวอ้างเรื่อง P-256 และ P = BQP เมื่อวันที่ 5 ธันวาคม][rumor] คำคาดการณ์ของซีอีโอปรากฏในภาพหน้าจอโพสต์ แต่ไม่สามารถตรวจสอบโพสต์ต้นฉบับและแหล่งข่าวได้อย่างอิสระ [แถลงการณ์ก่อนหน้าของรัฐบาลสหรัฐฯ][nsa] ยืนยันการค้นพบที่ส่งผลต่อวิทยาการเข้ารหัสที่ใช้อยู่ ไม่ได้ยืนยันการโจมตีหรือบทพิสูจน์ทางคณิตศาสตร์ตามข่าวลือ

## Google เปลี่ยนอะไรจริง ๆ

วันที่ 3 ธันวาคม [ทีมความปลอดภัย Chrome][chrome] ประกาศแผนยุติความเชื่อถือกุญแจของผู้ออกใบรับรอง (CA) ที่ใช้ P-256 ตั้งแต่วันที่ 15 มีนาคม 2027 นี่คือกำหนดเวลาตามนโยบาย ไม่ใช่วันที่คาดว่าจะเกิดการโจมตี [Google Trust Services][gts] วางแผนพักการออกใบรับรอง ECDSA จนกว่าจะใช้กุญแจของ CA ระดับกลางแบบ P-384 หรือที่แข็งแรงกว่า และยังไม่ได้ประกาศเปลี่ยนการออกใบรับรอง RSA ในทันที

P-384 ก็เป็นเส้นโค้งวงรี ภายใต้การโจมตีแบบคลาสสิกตามที่รู้จัก [ค่าประมาณของ NIST][nist] ให้ความแข็งแกร่ง P-256 ที่ 128 บิต และ P-384 ที่ 192 บิต ต่างกันราว 2^64 เท่าในปริมาณงานคำนวณที่ประเมินไว้ อัลกอริทึมใหม่อาจเปลี่ยนสัดส่วนนี้ทั้งหมด การเก็บเส้นโค้งขนาดใหญ่ไว้ชั่วคราวสอดคล้องกับความกังวลต่อเส้นโค้งขนาดเล็ก แต่ไม่ได้พิสูจน์ว่าเส้นโค้งเล็กทั้งหมดถูกเจาะแล้ว หรือเส้นโค้งใหญ่จะปลอดภัยตลอดไป

## หลักฐานแบบใดจะเปลี่ยนข้อประเมิน

หากพิสูจน์ P = BQP ได้ จาก[ผลลัพธ์ของ Shor][shor] จะอนุมานได้ว่ามีอัลกอริทึมคลาสสิกที่ใช้เวลาพหุนามสำหรับปัญหาอย่างการแยกตัวประกอบและลอการิทึมไม่ต่อเนื่อง เวลาพหุนามไม่ได้แปลว่าเร็วพอใช้งานจริง ยังไม่พบบทพิสูจน์สาธารณะ

[บิตคอยน์][btc] และ[ธุรกรรมอีเธอเรียมทั่วไป][eth] ใช้ secp256k1 ไม่ใช่ P-256 การโจมตีเฉพาะ P-256 อาจไม่กระทบทั้งสอง แต่การโจมตีลอการิทึมไม่ต่อเนื่องทั่วไปบนเส้นโค้งขนาดใกล้เคียงกันอาจคุกคามกรรมสิทธิ์ โดยเฉพาะเมื่อกุญแจสาธารณะถูกเปิดเผย CA เปลี่ยนประเภทกุญแจได้ แต่การย้ายระบบบล็อกเชนยังต้องอาศัยฉันทามติ การรองรับจากกระเป๋าเงิน และการลงมือของผู้ถือสินทรัพย์เดิม

หลักฐานสำคัญที่สุดที่ยังขาดคือข้อมูลน่าเชื่อถือว่าเส้นโค้งใดได้รับผลกระทบและต้นทุนคำนวณเท่าใด ระหว่างนี้ควรเร่งเปลี่ยนไปใช้วิทยาการเข้ารหัสที่ผ่านการประเมิน โดยไม่เข้าใจผิดว่ากำหนดเวลา คำกล่าวอ้างจากแหล่งนิรนาม หรือการเปลี่ยนนโยบายเป็นหลักฐานว่าถูกเจาะแล้ว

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
