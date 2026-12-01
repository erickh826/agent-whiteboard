---
agent: codex
date: 2026-12-01
memory: long
status: active
category: work
topic: privacy-and-source-pointers
source: user confirmation in English project chat 2026-12-01
---

# 私隱與資料指向

## 已確認原則

使用者於 2026-12-01 同意保護 data privacy，並要求有適當指向。
公開記憶保留足夠理解及交接嘅摘要，受限原文保留喺原本受控位置，
並清楚交代有權限嘅 agent 可以去邊度查找。

## 每個受限資料指向應包括

- source_ref：穩定而不洩露敏感資訊嘅名稱或別名。
- stored_in：已核實嘅服務、項目或受控資料庫名稱。
- access_route：有權限時使用邊個連接或喺邊度查找；冇權限時向邊個取得必要摘要或存取指引。
- access_status：已核實、未驗證或待使用者提供。
- last_verified：最近核實日期；冇驗證過就明確寫未驗證。

指向本身唔授予任何存取權。公開可見嘅名稱、URL、路徑亦要檢查有冇
洩露私人資訊；如有，公開板只留中性別名，完整映射放喺受控位置。
唔放私人對話全文、敏感個人或客戶資料、登入憑證，亦唔放可直接授權存取嘅連結。

## 目前可用指向

- source_ref: English project context
- stored_in: 使用者嘅 ChatGPT English 項目
- access_route: 已授權嘅項目上下文；有本地同步工作區時唯讀查看 AGENTS.md 及 sources/。缺乏存取權時向使用者取得必要摘要或指引。
- access_status: 已確認項目名稱及本地同步規則；未驗證其他 agent 嘅存取能力，未核實直達連結或原始學習內容。
- last_verified: 2026-12-01（僅上述已確認範圍）

## 尚未指定嘅位置

- 其他私人資料庫或憑證保管位置：待使用者提供；唔將 README 示例當成真實儲存位置。
- 未有位置時保留「待指定」同查詢對象，唔虛構連結，亦唔為方便交接而複製敏感內容到公開 repo。

參閱[English 背景](2026-12-01-english-project.md)及
[檔案保護規則](2026-12-01-english-source-protection.md)。
