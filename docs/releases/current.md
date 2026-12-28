# 目前版本

目前版本：**4.6.1**（2026-11-30）。[版本說明](https://github.com/rajatim/zhtw/releases/tag/v4.6.1)

## 4.7.0 重點

<!-- zhtw:disable -->
- 「返回」不再和後面的詞連在一起誤判。簡體中文 `返回文件夹` 現在會一次轉成「返回資料夾」。
- 修正八個含 `文档` 的簡體片語。例如 `请参阅配置文档` 轉成「請參閱設定文件」，`保存文档后关闭窗口` 轉成「儲存文件後關閉視窗」，`长期保存文档原件` 轉成「長期保存文件原件」。再次轉換也維持相同結果。片語以外的寫法沿用原有規則。
- TypeScript SDK（`zhtw-js`）需要 Node.js 22 以上。Node.js 20 已於 2026 年 4 月停止維護。其他 SDK 的最低需求與轉換 API 都不變。
<!-- zhtw:enable -->

## 4.6.1 重點

Python 的 `load_profile` 從 4.6.0 起就能載入自訂規則檔。如果兩條選用的規則對同一個來源詞指定不同目標，4.6.1 會在錯誤訊息中列出檔名、來源詞，以及每條規則的 ID 和目標詞。[自訂規則範例](../reference/rule-schema-v2.md)

## 4.5.0 重點

- 新增明確啟用的 JSON string value adapter，保留 object key、結構與未改內容。
- 新增 `explain` CLI 與跨 SDK API，回傳穩定規則 ID、span、layer、outcome 與 reason code。
- 新增 rule schema v2 metadata、穩定 ID 與人工 review lifecycle。
- 擴充 Unicode 17.0 漢字驗證與安全的中英數混合技術詞匯入。
- 強化 Jenkins-only 候選、驗證、供應鏈稽核、封裝 smoke test 與中斷後續跑。

完整修正與安全更新請看 [4.5.0 CHANGELOG](https://github.com/rajatim/zhtw/blob/main/CHANGELOG.md#450---2026-08-30)。

## 相容性

- Python：3.10～3.13。
- Java：11 以上；候選版本以 11、17、21 驗證。
- Node.js：22 以上；候選版本以 22、24 驗證。
- Rust：最低支援 toolchain 1.80.1，並驗證 stable。
- .NET：`netstandard2.0` 與 `net8.0`。
- Go 與 Browser WASM 的實際需求以各套件 README 為準。

所有 SDK 使用同一個版本。升級時不要混用不同版本的 runtime 與 shared data。

## 公開發布證據

公開 registry、GitHub tag、release notes 與 checksum 必須對應同一個候選內容。registry 接受版本後不會重用或覆寫；若內容需要修正，會發布下一個 patch 版本。

內部 Jenkins 收據與憑證操作不屬於公開 API。使用者可從 [GitHub Releases](https://github.com/rajatim/zhtw/releases) 與各套件 registry 核對正式成品。
