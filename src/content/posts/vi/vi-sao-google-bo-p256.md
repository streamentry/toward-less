---
title: "Vì sao Google bỏ P-256 nhưng vẫn giữ P-384?"
description: "Một thay đổi chính sách cụ thể đáng tin hơn lời đồn về sự sụp đổ của mật mã đường cong elliptic."
lang: vi
slug: vi-sao-google-bo-p256
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Ngày 4/12/2026, Martin Shkreli truyền đi các tuyên bố từ Godel Terminal của mình, gồm việc P-256 đã bị phá ở quy mô thực tế và dự đoán của một CEO công nghệ giấu tên rằng các đường cong elliptic sẽ sớm dễ bị phá. [OfficeChai đưa tin về tuyên bố P-256 và P = BQP ngày 5/12][rumor]. Dự đoán của CEO xuất hiện trong ảnh chụp bài đăng của Shkreli; chưa thể xác minh độc lập bài gốc và nguồn tin. [Tuyên bố trước đó của chính phủ Mỹ][nsa] xác nhận những phát hiện ảnh hưởng đến mật mã hiện hành, không xác nhận phương pháp tấn công hay chứng minh toán học được đồn đoán.

## Nhìn vào điều Google thực sự thay đổi

Ngày 3/12, [nhóm bảo mật Chrome][chrome] thông báo dự định ngừng tin cậy khóa của tổ chức chứng thực (CA) dùng P-256 từ ngày 15/3/2027. Đây là hạn chót chính sách, không phải ngày dự báo bị tấn công. [Google Trust Services][gts] dự định tạm ngừng cấp chứng chỉ ECDSA cho đến khi triển khai khóa trung gian P-384 trở lên; không công bố thay đổi tức thời đối với việc cấp chứng chỉ RSA.

P-384 cũng là đường cong elliptic. Theo [ước lượng của NIST][nist] với các phương pháp tấn công cổ điển thông thường, P-256 có độ an toàn 128 bit, còn P-384 là 192 bit. Khối lượng tính toán ước tính chênh nhau khoảng 2^64 lần. Thuật toán mới có thể thay đổi hoàn toàn tỷ lệ này. Giữ đường cong lớn hơn làm giải pháp chuyển tiếp phù hợp với lo ngại về đường cong nhỏ hơn; điều đó không chứng minh tất cả đường cong nhỏ đã bị phá hay đường cong lớn sẽ an toàn mãi.

## Bằng chứng nào sẽ thay đổi nhận định?

Nếu P = BQP được chứng minh, từ [kết quả của Shor][shor] sẽ suy ra thuật toán cổ điển thời gian đa thức cho các bài toán như phân tích thừa số và logarithm rời rạc. Thời gian đa thức không đồng nghĩa với tốc độ thực dụng. Chưa tìm thấy chứng minh công khai.

[Bitcoin][btc] và [giao dịch Ethereum thông thường][eth] dùng secp256k1, không phải P-256. Điểm yếu riêng của P-256 có thể không ảnh hưởng đến chúng. Nhưng phương pháp tổng quát giải logarithm rời rạc trên các đường cong có kích thước tương tự có thể đe dọa quyền sở hữu, nhất là khi khóa công khai đã lộ. Các CA có thể đổi loại khóa; blockchain còn cần đồng thuận, ví tương thích và hành động của người đang nắm giữ tài sản.

Bằng chứng còn thiếu quan trọng nhất là xác định đáng tin cậy đường cong nào bị ảnh hưởng và chi phí tính toán là bao nhiêu. Trong lúc đó, hãy đẩy nhanh việc chuyển đổi mật mã đã được đánh giá, đừng nhầm hạn chót, nguồn tin giấu tên hay thay đổi chính sách với một cuộc phá mã đã được chứng minh.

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
