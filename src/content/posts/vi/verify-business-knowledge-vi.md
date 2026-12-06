---
title: "Có thể kiểm chứng nghiệp vụ mà không cần thông thạo cả ngành?"
description: "Một cách tiếp cận lấy cảm hứng từ chứng minh không tiết lộ tri thức để tạo đặc tả có thể kiểm chứng."
lang: vi
slug: verify-business-knowledge-vi
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Kỹ sư được giao tự động hóa quy trình xuất nhập khẩu đứng trước một bài toán khó. Học hết nghiệp vụ mất nhiều thời gian, nhưng lập trình từ đặc tả thiếu sót có thể gây thiệt hại lớn. Liệu kỹ sư có thể kiểm chứng đặc tả đã sẵn sàng mà không cần trở thành chuyên gia trong ngành?

## Bài học từ Zero-Knowledge Proof

Trong [bài báo năm 1989 của Goldwasser, Micali và Rackoff][zk], chứng minh không tiết lộ tri thức xác lập một mệnh đề hình thức mà không cung cấp thêm tri thức ngoài việc mệnh đề đó đúng. Phép tương đồng đáng suy ngẫm: kiểm chứng một điều và khám phá ra điều đó có thể là hai công việc khác nhau.

Nhưng yêu cầu nghiệp vụ không phải mệnh đề toán học với mô hình hình thức đã thống nhất. Một tài liệu nhất quán vẫn có thể bỏ sót ngoại lệ hải quan mà không ai tham gia rà soát biết đến. Chỉ đọc tài liệu ấy không thể xác lập rằng nó bao quát toàn bộ nghiệp vụ.

## Đặc tả đi kèm bằng chứng

Hãy thử xây dựng một hợp đồng bàn giao. Trước khi lập trình, mỗi quy trình cần có:

- Phạm vi rõ ràng, các vai trò, đầu vào, đầu ra và chuyển đổi trạng thái, kể cả ngoại lệ.
- Quy tắc tường minh, nguồn gốc, người chịu trách nhiệm và danh sách giả định chưa được giải quyết.
- Ca kiểm thử nghiệm thu cụ thể, kết quả mong đợi, kể cả trường hợp thất bại.
- Bằng chứng độc lập: giao dịch lịch sử tiêu biểu, quy định có thẩm quyền và xác nhận của chuyên gia nghiệp vụ.

Kỹ sư kiểm tra tính nhất quán và khả năng kiểm thử; người phụ trách nghiệp vụ đối chiếu mô hình với thực tế. [Sổ tay kỹ thuật hệ thống của NASA, mục 2.4][nasa], phân biệt tương tự: verification kiểm tra sự phù hợp với yêu cầu, còn validation kiểm tra sự phù hợp với mục đích sử dụng.

## Thử nghiệm

Chọn một quy trình nhỏ, chẳng hạn phê duyệt lô hàng. Yêu cầu chuyên gia cung cấp các tình huống, sau đó giữ lại một số giao dịch lịch sử để kiểm thử độc lập. Cho đội kỹ thuật triển khai theo hợp đồng, so sánh kết quả với các tình huống giữ lại và cùng chuyên gia tìm nguyên nhân sai lệch. Vượt qua kiểm thử là bằng chứng trong phạm vi đó, không phải chứng minh tính đầy đủ tuyệt đối.

Đây là đề xuất, không phải bảo đảm mật mã. Kỹ sư vẫn cần đủ hiểu biết để chất vấn giả định và phát hiện hành vi không an toàn. Khi AI giảm công sức viết code, năng lực khan hiếm có thể ngày càng là chuyển tri thức nghiệp vụ ngầm thành đặc tả có bằng chứng và kiểm thử được. Mục tiêu là tri thức tối thiểu cần thiết, không phải không cần tri thức.

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
