# AI Project Hub（AIPH）｜AI 多專案管理中樞

**專案管理 · 知識延續 · AI 協作**

**增強人類能力，而不讓渡人類主導權。**

統一管理、多元專案、人類掌控。

**Human-led 人類主導 · Engineering-driven 工程方法 · Evidence-based 實證導向**

開源 AI 原生專案管理及知識延續研究框架，用於協調多個 AI 輔助專案、管理跨專案相依性、重用 Agent Skills，以及跨 AI 對話與 Agent 工作接續。採文件式架構，不需託管服務。

[English](README.md) · [快速開始](#快速開始) · [架構](docs/architecture.md) · [合成案例](examples/README.md)

## 研究目的

同時管理多個 AI 專案，不應要求人類反覆重建工作脈絡、維護重複報表或監督 AI 的每個步驟。AIPH 研究如何讓中央 AI 依各專案既有證據形成整體管理分析、協調相依關係並延續工作，同時保留各專案的權威與獨立性。降低管理成本是研究目標，不是本候選已量測證實的效益。

## 適合哪些人？

同時管理多個 AI 輔助專案的開發者、研究者及專業工作者，若需要恢復工作脈絡、協調 AI Agent、找出優先阻礙或保存重要決策，又不希望增加每日回報，可以使用 AIPH 配合原有工作工具。

**預設不新增知識紀錄。** 日常工作留在對話中；僅在明確要求、重大階段完成且需長期保存，或實際接續缺少必要脈絡時才留檔。已有來源直接引用，只整合必要紀錄。

## 核心能力

| 工作需求 | 使用入口 |
| --- | --- |
| 掌握多專案狀態、優先事項及阻礙 | [中央管理 Skill](skills/aiph-hub-management/SKILL.md) |
| 不改寫既有規格地接入專案 | [專案接入 Skill](skills/aiph-project-integration/SKILL.md) |
| 保存知識、決策及驗證證據 | [共用管理規範](system/MANAGEMENT_PROTOCOL.md) |
| 跨對話及 Agent 接續 | [單一接入模板](templates/AIPH.md) |
| 分離私人資料並在升級時保留 | [工作區模板](templates/workspace/README.md)、[升級方法](docs/upgrade.md) |

## 運作方式

```mermaid
flowchart TD
    H[人類目標與授權] --> B[中央 AI：統籌分析及協調]
    B <--> A[專案 AI A]
    B <--> C[專案 AI B]
    A --> E[執行 AI：授權內工作]
    C --> F[執行 AI：授權內工作]
    A --> K[私人紀錄及證據]
    C --> K
    K --> B
    B --> H
```

角色不綁定平台或 Agent 數量。整體總覽從既有紀錄衍生，不另立權威資料。本版本不包含自動派工、監控或跨對話通訊。詳見[架構](docs/architecture.md)。

## 快速開始

1. 解壓候選並核對 Manifest；參考[繁中快速開始](docs/README.zh-TW.md)及[詳細使用說明](docs/getting-started.md)，由[模板](templates/workspace/README.md)在公開 Git 工作樹之外建立私人工作區。
2. 提供中央 AI [啟動指示](system/HUB_INSTRUCTIONS.md)、[框架設定](system/AIPH_PROJECT.md)、[規範](system/MANAGEMENT_PROTOCOL.md)、[中央管理 Skill](skills/aiph-hub-management/SKILL.md)及實際私人工作區設定。無檔案能力時提供必要附件。
3. 各專案使用 [AIPH.md](templates/AIPH.md) 或可授權讀取的本機母本；Part A 不改，Part B 由專案自行維護，設定副本交私人 Inbox。
4. 請中央 AI 依實際來源提出專案總覽、關鍵阻礙或下一步。只提供必要且獲授權的資料；文件不授予工具或操作權限。

### 直接讓 AI 試用

```text
讀取 AIPH 框架及合成總覽案例，找出最重要的跨專案阻礙，
引用證據並提出下一步及責任者。不要假設存取權限或新增知識紀錄。
```

AI 助理可依需求選用[中央管理 Skill](skills/aiph-hub-management/SKILL.md)或[專案接入 Skill](skills/aiph-project-integration/SKILL.md)。兩者均提供 SKILL.md 描述資訊；未核實環境可讀性時應明確提供必要框架及設定檔，不假設自動發現、安裝或執行。

## 示範：跨專案協調

虛構的 ATLAS 研究專案及 LUMEN 介面專案展示相依關係、證據衝突及工作接續。由[合成總覽輸入](examples/portfolio.md)開始；[案例說明](examples/README.md)提供預期分析。這些是合成測試素材，不是真實成果或獨立 AI 實測。

## 證據與公開狀態

**v0.1.0-rc.4 — 公開研究預覽版。** RC4 收緊知識留檔條件並改善需求導向的探索入口；原 schema 與 T01–T10 驗收條件不變，新增不例行留檔的補充回歸測項。公開預覽不等於正式版本驗收，獨立 AI／執行環境驗證仍待完成。這是文件式框架，不是獨立 App、資料庫、API 或自動 Agent 執行平台。靜態檢查不證明獨立 AI 行為、品質、時間、成本或人類能力改善。參考[驗收規格](tests/ACCEPTANCE.md)、[快照清單](MANIFEST.md)、[版本紀錄](CHANGELOG.md)。英文規範為本候選權威；中文入口供使用及理解。

## 相關研究

[Human-AI Engineering｜人機協同工程](https://github.com/yolin9202002-rgb/ai-management-engineering) 研究 Agent Skills、工程工作方法；[AI-assisted Professional Development（APD）](https://github.com/yolin9202002-rgb/ai-assisted-professional-development) 研究將經歷轉化為有結構的專業知識。三項研究共享人類主導權與能力增強理念，可各自獨立使用，互非必要依賴。

## 授權

採用 [MIT 授權](LICENSE)，適用於本公開框架、文件、空白模板及合成示範；不涵蓋使用者私人工作區、私人輸入或另有權利歸屬的第三方材料。公開預覽與正式發布條件見[驗收規格](tests/ACCEPTANCE.md)。
