# Bộ Não AI Của Sếp Thịnh

Kho riêng tư chứa hồ sơ cá nhân, quy tắc làm việc, năng lực và đội quân agent của Sếp. Mọi AI khi được cấp quyền đọc kho này phải tuân thủ `AGENTS.md` trước khi làm bất kỳ việc gì.

## Cấu trúc
- `AGENTS.md` — quy tắc bắt buộc cho mọi AI.
- `profile.md` — Sếp là ai.
- `preferences.md` — cách Sếp muốn AI làm việc.
- `capabilities.md` — ba mảng năng lực: KHTN, Coding, Edit Video.
- `swarm.md` — đội 6 agent săn GitHub và cách phối hợp.
- `toolkit.md` — danh mục repo đã kiểm chứng, kèm cảnh báo bảo mật.
- `projects.md` — dự án đang làm.
- `learnings.md` — nhật ký AI học được về Sếp.

## Nạp vào AI
- **Claude Code**: đặt `AGENTS.md` vào `CLAUDE.md` ở gốc repo, thư mục `.claude/skills/` chứa các SKILL.md.
- **Gemini CLI**: đặt custom command trong `~/.gemini/commands/`, tham chiếu `toolkit.md` khi cần gọi skill video.
- **ChatGPT / Claude / Gemini web**: dán nội dung `AGENTS.md` + `preferences.md` vào đầu phiên, hoặc dùng tính năng Memory/Project.
