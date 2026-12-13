# AI Project Hub（AIPH）繁體中文快速開始
AIPH 是 AI 多專案管理中樞，首版為文件與 Skill 驅動的管理框架，非獨立 App 或已連線的自動管理平台。英文規範為本候選的唯一權威；AI 可依使用者語言解釋及產出紀錄，保留 schema 欄位、狀態及八章順序。中文正文可附英文規定章名以利核對。

1. 解壓公開候選，核對 Manifest。將 templates/workspace 複製至公開 Git 工作樹之外的私人目錄，依使用者資訊填 WORKSPACE.md。
2. 中央 AI 讀 system 下三份 MD、Hub Management Skill、私人 WORKSPACE.md；接入時按需讀 Project Integration Skill 或 AIPH.md。無本機能力就提供必要附件，不能假設可讀其他 Chat。
3. 各專案 Chat 使用 templates/AIPH.md：Part A 不改，Part B 自行維護，原有專案指示加入最小觸發。具本機能力的 AI 直接按需讀母本，不強制複製。接入副本提交私人 Inbox。
4. 由中央 AI 根據實際來源提供專案總覽、優先工作、跨專案協調及審查；一般工作不額外回報，預設不新增知識紀錄；僅在明確要求、重大階段完成且需保存，或真正接續缺少必要脈絡時依規範第 1 節留檔。必要 HANDOFF 同一份供保存及接續。
5. 所有正式採用、寫入、入庫、公開發布依實際授權；不要把私人 Workspace 提交公開 Repo。更新只替換共用層，保留各專案自身資料。

詳細：[Getting started](getting-started.md)、[Architecture](architecture.md)、[Upgrade](upgrade.md)、[驗收](../tests/ACCEPTANCE.md)。目前為 v0.1.0-rc.4 公開研究預覽版，採 [MIT 授權](../LICENSE)；獨立 AI 行為驗收與正式版本發布仍待完成。
