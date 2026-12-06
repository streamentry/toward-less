---
title: "Cẩm nang phát triển game cho AI coding agent"
description: "79 kỹ năng phát triển game mã nguồn mở và bằng chứng về bộ định tuyến."
lang: vi
slug: game-development-agent-skills-vi
translationKey: awesome-gamedev-agent-skills-2026
pubDatetime: 2026-12-06T11:30:00+07:00
draft: false
featured: false
tags: [technology]
---

AI coding agent có thể viết mã game. Để làm game tốt còn cần kiến thức về engine, óc phán đoán thiết kế, đồ họa đồng nhất và kiểm thử.

[Awesome GameDev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) do Abhishek Barali tạo ra, theo giấy phép Apache-2.0, cung cấp 79 kỹ năng chuyên biệt và bộ định tuyến cho 12 engine: Godot, Unity, Unreal, Ebitengine, Phaser, PixiJS, three.js, Bevy, pygame, LÖVE, Defold và Roblox.

Danh mục bao gồm vật lý, sinh nội dung theo thuật toán, lưu game, thiết kế màn chơi, cảm giác chơi, giao diện, game giải đố, RPG và phát hành trên Steam hoặc itch.io. [Quy trình đồ họa](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) yêu cầu xác định mục tiêu hình ảnh, tạo nhóm tài nguyên đồng nhất, kiểm tra kỹ thuật, ghi nhận giấy phép và kiểm tra trong game đang chạy.

## Chọn đúng kiến thức

[Bộ định tuyến](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/router/SKILL.md) nhận diện engine từ tệp dự án, kiểm tra phiên bản đã cố định và chọn hướng dẫn theo nhiệm vụ. Ví dụ, nhảy hai lần trong Godot có thể dùng `godot-2d-movement` cùng `platformer` thay vì nạp toàn bộ danh mục.

## Bằng chứng và giới hạn

[Đánh giá ngày 11/11/2026](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/evals/RESULTS.md) báo cáo tỷ lệ chọn đúng 98,7% bằng Claude Opus 5.5 trên 237 prompt cần kích hoạt kỹ năng trong tập 366 prompt; nhóm cần nhiều kỹ năng đạt 80%. Nhóm duy trì báo cáo đã thử ví dụ mã trên bộ công cụ của 10 trong 12 engine, nhưng chưa thử Unity Editor, Unreal Editor và Roblox Studio. Kết quả do mô hình chấm không phải bằng chứng độc lập rằng game sẽ tốt hơn.

## Dùng thử

Định dạng Agent Skills mở hỗ trợ Codex, Claude Code, Cursor và các agent tương thích khác. Dùng `--list` để xem trước nội dung cài đặt, kiểm tra hướng dẫn bên thứ ba và chỉ cài kỹ năng phù hợp khi có thể.

```bash
npx skills add gamedev-skills/awesome-gamedev-agent-skills
```

So sánh cùng một tính năng khi có và không có kỹ năng: đo bản build chạy được, lỗi hồi quy và công sửa thủ công. Sau đó cho người chơi thật trải nghiệm. Kỹ năng có thể giúp agent làm game đúng kỹ thuật; chúng không chứng minh game đáng chơi.
