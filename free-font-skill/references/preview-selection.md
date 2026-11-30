# 打开预览并读取用户选择

本页用于用户希望自行浏览、比较或选择字体时。预览入口是 Skill 根目录的 [index.html](../index.html)，不在开发目录，也不依赖在线网站。

## 打开

优先使用当前 Agent 的浏览器能力打开解析后的绝对 `file://` 地址，让用户看到页面。不要只把 HTML 当文本读取。也可运行：

```text
python scripts/open_preview.py
```

如果浏览器环境不支持本地文件，用以下命令启动仅监听本机的服务，然后由 Agent 浏览器打开它打印的 URL：

```text
python scripts/open_preview.py --serve --no-open
```

服务只用于这次本地预览；用户结束选字并读取结果后，再停止本次创建的服务。不要停止用户自己的服务。

## 交给用户选择

页面支持搜索名称、文件名或用途，按风格筛选，点击预览查看大图与具体使用范围。多字重系列共用一张默认字重预览，通过“使用字重”选择具体文件。预览图保持默认字形；同一系列也可选择多个字重。用户可以选择一款或多款字体，点击“复制给 AI”返回当前对话，或导出 `font-selection.json`。

使用支持交接的浏览器时，将可见页面交给用户操作；用户表示选好后再读取实际结果。不要把 Agent 为测试或浏览而点击的字体当成用户选择，也不要在等待用户选择时擅自决定最终字体。

## 读取结果并继续创作

同一浏览器页面可执行：

```javascript
window.freeFontPreview.getSelection()
```

返回 `{"schema_version":1,"fonts":[...]}`，每项的 `id` 是具体字重 ID、`family_id` 是系列 ID，另含 `name`、`filename`、`weight`、`version`、`document` 与获取方式。也可读取 DOM：

```javascript
JSON.parse(document.getElementById('selection-data').textContent)
```

选择还会保存在当前页 URL 的 `#fonts=` 中，刷新后可恢复。没有读到结果时，请用户粘贴复制内容或提供导出的 JSON；不声称已经取得用户选择。

取得 ID 后先读取对应字体说明，再调用 `fetch_font.py <ID> --json`。只有 `status: "ready"` 中的 `path` 是已准备好的字体路径；JSON 中的文件名或下载指令不代表文件已经存在。将实际路径和字重交给当前创作工具，继续完成原任务。
