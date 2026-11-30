# Roadmap

Roadmap 是方向，不是日期承諾。相容性或範圍改變會先以 Issue、設計文件與測試確認。

## 4.5.0：已完成

- JSON string value adapter。
- 跨 SDK `explain` 與穩定 rule event。
- Rule schema v2 與 human review metadata。
- 強化跨 SDK 封裝、驗證與發布證據。
- 雙語公開產品文件與文件 gate。

## 4.6.0 已於 2026 年 11 月 30 日發布

PyPI 版已提供[實驗性 Python 文字 profile](rule-schema-v2.md)。呼叫 `load_profile` 即可用本機檔案中已核准的規則轉換文字或查詢命中原因。`general` profile 維持標準轉換行為。

## 4.6.x 後續規劃

- 首個修正版預計改善自訂檔案的衝突訊息，列出兩條規則與各自的目標詞。
- 蒐集實際編寫詞庫的使用者回饋，作為改善規則編寫與遷移工具的依據，再決定是否讓 `zhtw explain` 或其他 SDK 支援 profile。
- 為下一輪評測準備獨立資料與審查準則。

## 4.7.0 與 5.0.0：條件式方向

- 只有在公開 API 或轉換契約成熟後，才擴充 profile、context 或更完整的結構化 adapter。
- 只有真正需要不相容改變時才進 5.0.0；不為了排程製造 major version。

Blind-v3 尚未執行，也不是 4.5.0 的 release condition。新的精準度主張必須先凍結版本、資料與評分方式，再公開結果。

想提案請開 [GitHub Issue](https://github.com/rajatim/zhtw/issues)；錯轉案例請先看[貢獻方式](../guides/contributing.md)。
