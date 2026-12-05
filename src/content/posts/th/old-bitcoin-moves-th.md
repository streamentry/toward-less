---
title: "เมื่อบิตคอยน์เก่า 800 BTC เคลื่อนไหว เรารู้อะไรจริง ๆ"
description: "คำเตือนด้านวิทยาการเข้ารหัสจาก AI บิตคอยน์ที่ไม่ได้เคลื่อนไหว และความต่างระหว่างลายเซ็นที่ถูกต้องกับเจ้าของที่ชอบธรรม"
lang: th
slug: old-bitcoin-moves-th
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

วันที่ 3 ธันวาคม 2026 ตามภาพหน้าจอโพสต์ของ [Galaxy Research (@glxyresearch)][g] รางวัลจากการขุดบิตคอยน์ 16 รายการในเดือนธันวาคม 2009 และมกราคม 2010 รายการละ 50 BTC ถูกโอนเป็นครั้งแรก รวม 800 BTC หรือประมาณ 47 ล้านดอลลาร์ตามราคาที่รายงาน เหรียญเหล่านี้ไม่ได้เคลื่อนไหวมาเกือบ 17 ปี ตัวเลขมาจากภาพหน้าจอ ไม่สามารถเข้าถึงโพสต์ชุดต้นฉบับและยังไม่ได้ตรวจสอบธุรกรรมอย่างอิสระ [Crypto.news][c] และ [Decrypt][d] รายงานการโอนดังกล่าวโดยอ้างถึงการวิเคราะห์ของ Galaxy เช่นกัน

## คำเตือนมีจริง แต่ยังไม่พิสูจน์ว่าถอดระบบเข้ารหัสได้

วันที่ 2 ธันวาคม [ONCD, NSA และ CISA][n] ยืนยันการค้นพบด้วยความช่วยเหลือของ AI ที่มีผลต่อวิทยาการเข้ารหัสในปัจจุบัน แต่ประเมินว่ายังไม่ใช่ภัยคุกคามที่เกิดขึ้นทันทีและเป็นวงกว้าง [บริษัทเทคโนโลยีแปดแห่ง][o] สนับสนุนการเร่งย้ายไปสู่มาตรฐานการเข้ารหัสหลังยุคควอนตัม

วันเดียวกัน นักวิทยาการเข้ารหัส [Filippo Valsorda][v] สงสัยว่าเส้นโค้งวงรีขนาด 256 บิตอาจมีจุดอ่อน นี่คือการตีความ ไม่ใช่วิธีโจมตีที่ได้รับการเปิดเผย [RFC 9151 เดือนเมษายน 2022][r] แสดงว่าพารามิเตอร์ที่แข็งแรงกว่าบางตัวได้รับความสำคัญมาก่อนหลายปีแล้ว

## ทำไมสิทธิความเป็นเจ้าของจึงเสี่ยง

[ลายเซ็น ECDSA และ Schnorr][b] ของบิตคอยน์ใช้ secp256k1 หากการกู้คืนกุญแจส่วนตัวบนเส้นโค้งนี้ทำได้จริง กุญแจสาธารณะที่เปิดเผยแล้วจะกลายเป็นความเสี่ยง อีเธอเรียมมีความเสี่ยงด้านลายเซ็นบัญชีเช่นกัน หากเส้นโค้งที่เกี่ยวข้องได้รับผลกระทบ ลายเซ็นของผู้ตรวจสอบธุรกรรมและระบบพิสูจน์บางชนิดก็อาจเปราะบาง การขุดและเพดานอุปทานไม่ได้พังลงโดยอัตโนมัติ

[BIP 360 ของบิตคอยน์][p] ยังเป็นร่างข้อเสนอ ไม่ใช่การป้องกันหลังยุคควอนตัมอย่างสมบูรณ์ วันที่ 23 พฤศจิกายน [Kev Wedderburn แห่ง Ethereum Foundation][e] อธิบายแผนใช้ลายเซ็นและคอมมิตเมนต์ที่อาศัยฟังก์ชันแฮช

## การโอนไม่ได้บอกอะไร

เจ้าของอาจเปลี่ยนวิธีเก็บรักษาทรัพย์สินเพื่อตอบสนองต่อคำเตือน ยังมีอีกแรงจูงใจที่เป็นไปได้ ในเดือนพฤษภาคม [Alex Thorn แห่ง Galaxy][t] รายงานคดีในนิวยอร์กที่เรียกร้องกรรมสิทธิ์เหนือ 39,069 ที่อยู่ที่ไม่ได้เคลื่อนไหว ยังไม่ได้ยืนยันว่ารางวัล 16 รายการนี้อยู่ในรายชื่อหรือไม่ ทั้งสองสำนักรายงานว่าที่อยู่ต้นทางทั้ง 16 แห่งอยู่ในคดีดังกล่าว ประวัติการขุดที่เกี่ยวข้องกันและการโอนไปยังที่อยู่ P2WSH ใหม่สอดคล้องกับการเปลี่ยนวิธีเก็บรักษาแบบประสานกัน แต่ไม่ได้พิสูจน์ว่าเป็นเช่นนั้น

ธุรกรรมที่ถูกต้องไม่ได้บอกว่าผู้ลงนามเป็นเจ้าของเดิม ขโมย หรือรัฐบาล รัฐอาจมีความสามารถลับได้ แต่ไม่มีหลักฐานการมีส่วนร่วมของรัฐในเรื่องนี้

การสาธิตการกู้คืนกุญแจโดยอิสระ หรือการโอนโดยไม่ได้รับอนุญาตที่ได้รับการยืนยันจากเจ้าของหลายรายที่ไม่เกี่ยวข้องกัน จะทำให้ต้องเปลี่ยนการประเมิน ระหว่างนี้ควรจริงจังกับคำเตือนโดยไม่ถือว่าความบังเอิญเป็นหลักฐาน ต้องย้ายระบบก่อนที่การโจมตีจะทำได้จริง เพราะหลังจากนั้นลายเซ็นเดียวกันอาจเป็นของเจ้าของหรือผู้โจมตีก็ได้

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
