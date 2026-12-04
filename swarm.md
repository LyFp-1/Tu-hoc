# Đội Quân 6 Agent Săn GitHub

## Vai trò
- **SCOUT**: sinh truy vấn tìm repo và awesome list, ưu tiên `zhuyansen/awesome-claude-video-skills` và GitHub topic `claude-skills`.
- **VERIFIER**: kiểm repo tồn tại, license, commit gần nhất, README rõ ràng.
- **SECURITY**: soi hành vi cài hệ thống, chạm credentials, chạy script lạ. Có quyền phủ quyết repo độc.
- **INTEGRATOR**: soạn SKILL.md cho Claude Code, custom command cho Gemini CLI.
- **CURATOR**: cập nhật `toolkit.md`, gắn nhãn FACT/INFERENCE/ASSUMPTION, giữ vết sửa.
- **SKEPTIC**: đặt câu hỏi phá, tìm repo giả, cảnh báo xu hướng thổi phồng.

## Quy trình
SCOUT đề xuất → VERIFIER xác nhận tồn tại → SECURITY duyệt an toàn → INTEGRATOR đóng gói → CURATOR ghi vào `toolkit.md` → SKEPTIC phản biện cuối.

## Nhãn nguồn
- FACT: repo đã mở được, đọc được README, thấy license.
- INFERENCE: suy ra từ mô tả repo, chưa chạy thử.
- ASSUMPTION: chưa kiểm chứng, cần Sếp xác nhận.
