---
title: "Khi 800 Bitcoin lâu năm dịch chuyển, ta thực sự biết gì?"
description: "Cảnh báo mật mã từ AI, Bitcoin bất động và sự khác nhau giữa chữ ký hợp lệ với quyền sở hữu."
lang: vi
slug: khi-800-bitcoin-cu-dich-chuyen
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Ngày 3/12/2026, theo ảnh chụp bài đăng của [Galaxy Research (@glxyresearch)][g], 16 phần thưởng đào Bitcoin, mỗi phần 50 BTC, từ tháng 12/2009 và tháng 1/2010 đã được chuyển lần đầu: 800 BTC, trị giá khoảng 47 triệu USD theo mức giá được nêu. Chúng đã bất động gần 17 năm. Không truy cập được chuỗi bài gốc và chưa tái kiểm chứng độc lập các giao dịch. [Crypto.news][c] và [Decrypt][d] cũng đưa tin về các giao dịch, dẫn phân tích của Galaxy.

## Cảnh báo có thật, việc phá mật mã chưa được chứng minh

Ngày 2/12, [ONCD, NSA và CISA][n] xác nhận những phát hiện nhờ AI có ảnh hưởng đến mật mã đang sử dụng, nhưng đánh giá chúng chưa tạo ra mối đe dọa tức thời và trên diện rộng. [Tám công ty công nghệ][o] ủng hộ đẩy nhanh việc chuyển sang chuẩn hậu lượng tử.

Chuyên gia mật mã [Filippo Valsorda, viết cùng ngày][v], nghi ngờ điểm yếu ở đường cong elliptic 256 bit. Đây là cách diễn giải, không phải một phương pháp tấn công đã được công bố. [RFC 9151 tháng 4/2022][r] cho thấy một số tham số mạnh hơn đã được ưu tiên từ nhiều năm trước.

## Vì sao quyền sở hữu bị đe dọa

Bitcoin sử dụng secp256k1 cho cả [chữ ký ECDSA và Schnorr][b]. Nếu việc suy ra khóa riêng trên đường cong này trở nên khả thi, các khóa công khai đã lộ sẽ là điểm yếu. Ethereum cũng chịu rủi ro ở chữ ký tài khoản; nếu những đường cong liên quan bị ảnh hưởng, chữ ký của trình xác thực và một số hệ chứng minh cũng có thể gặp nguy hiểm. Việc đào Bitcoin và giới hạn nguồn cung không tự động bị phá.

[BIP 360 của Bitcoin][p] vẫn là đề xuất dự thảo, chưa phải bảo vệ hậu lượng tử đầy đủ. Ngày 23/11, [Kev Wedderburn thuộc Ethereum Foundation][e] trình bày kế hoạch dùng chữ ký và cam kết dựa trên hàm băm.

## Giao dịch không nói được điều gì

Chủ sở hữu có thể đổi cách lưu ký để đối phó với cảnh báo. Còn một động cơ khác: tháng 5, [Alex Thorn của Galaxy][t] phân tích vụ kiện ở New York đòi quyền sở hữu 39.069 địa chỉ bất động. Chưa xác minh 16 phần thưởng này có nằm trong danh sách đó không. Cả hai bài báo cho biết 16 địa chỉ nguồn đều được nêu trong vụ kiện. Lịch sử đào có liên hệ và việc chuyển vào các địa chỉ P2WSH mới phù hợp với giả thuyết chuyển đổi lưu ký có phối hợp, nhưng không chứng minh giả thuyết đó.

Giao dịch hợp lệ không cho biết người ký là chủ cũ, kẻ trộm hay chính phủ. Một quốc gia có năng lực bí mật là điều có thể hình dung, nhưng ở đây không có bằng chứng về sự can thiệp của nhà nước.

Thử nghiệm khôi phục khóa độc lập hoặc giao dịch trái phép được xác nhận từ nhiều chủ sở hữu không liên quan sẽ làm thay đổi đánh giá. Hiện tại, hãy coi trọng cảnh báo mà không biến sự trùng hợp thành bằng chứng. Việc chuyển đổi phải đi trước lúc mật mã bị phá ở quy mô thực tế: sau đó, cùng một chữ ký có thể đại diện cho cả chủ sở hữu lẫn kẻ tấn công.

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
