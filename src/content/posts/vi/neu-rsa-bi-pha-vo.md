---
title: "Nếu RSA bị phá vỡ, ai có thể đọc được quá khứ?"
description: "Vì sao đột phá mật mã có thể làm lộ bí mật nhiều năm trước, và giới hạn của kịch bản này."
lang: vi
slug: neu-rsa-bi-pha-vo
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

Một bức điện ngoại giao bị thu thập hôm nay có thể hết giá trị vào ngày mai, nhưng cũng có thể ảnh hưởng đến một cuộc đàm phán mười năm sau.

Nếu RSA bị phá vỡ ở quy mô thực tế, liệu người khác có thể đọc bức điện ấy? **Điều đó phụ thuộc vào cách hệ thống thiết lập khóa mã hóa.**

## Không có chìa khóa vạn năng

Các kết nối TLS đời cũ dùng RSA để truyền khóa và email mã hóa bằng khóa RSA có thể bị lộ nếu bản mã cần thiết đã được lưu lại. TLS 1.3 loại bỏ cơ chế truyền khóa RSA: phá chữ ký RSA không đủ để khôi phục khóa phiên cũ được thiết lập bằng ECDHE (trao đổi khóa Diffie–Hellman tạm thời trên đường cong elliptic). Tuy nhiên, việc xác thực danh tính và chữ ký số vẫn bị đe dọa.

Máy tính lượng tử đủ mạnh chạy thuật toán Shor sẽ đe dọa cả RSA lẫn mật mã đường cong elliptic thông thường. AES-256 với khóa được bảo vệ độc lập không bị phá theo cùng cơ chế. Nhưng dùng AES-256 không tự động khiến cả hệ thống an toàn: cách thiết lập khóa vẫn rất quan trọng.

## Giá trị của sự im lặng

Quốc gia bí mật đạt được đột phá này có thể có lợi thế tình báo. Công bố nó sẽ thúc đẩy đối phương thay đổi hệ thống, nên giữ bí mật có thể là lựa chọn hợp lý. Đây là suy luận về động cơ, không phải bằng chứng quốc gia nào đã làm được.

NIST gọi nguy cơ hồi tố này là *harvest now, decrypt later*: thu thập hôm nay, giải mã sau. Năm 2024, NIST ban hành ML-KEM để thiết lập khóa, ML-DSA và SLH-DSA cho chữ ký số. Chúng được thiết kế để chống tấn công lượng tử, không phải lời bảo đảm chống mọi phát hiện tương lai.

Câu hỏi thực tế không chỉ là khi nào máy tính lượng tử xuất hiện. Đó là thông tin cần được giữ kín bao lâu, và mất bao lâu để thay thế mật mã dễ tổn thương. Hãy kiểm kê các phụ thuộc mật mã và ưu tiên bí mật có giá trị lâu dài trước khi nguy cơ trở nên đo đếm được.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
