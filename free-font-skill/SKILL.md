---
name: free-font-skill
display_name: AI 创作精选免费字体库
display_name_en: Curated Free Fonts for AI Creation
description: 为海报、图片、演示稿、文档、网页和视频等 AI 创作选择免费商用字体；可主动打开字体预览页让用户选字，读取所选字体说明，按需获取单个字体并缓存后接入当前创作。
description_zh: 为 Agent 精选免费可商用的中文与英文字体，支持预览选字、按需下载和缓存，用于视频、PPT、海报及更多创作。
description_en: Discover curated Chinese and Latin fonts for commercial AI projects. Preview and choose fonts, then download and cache only the weights needed for videos, slides, posters, and more.
version: "0.11.3"
author: dayuanlog
examples_zh:
  - 为我的文化活动海报推荐合适的中文标题字体。
  - 打开字体预览页，让我选择 PPT 的标题和正文字体。
  - 下载 Birthstone，用于视频中的英文装饰标题。
examples_en:
  - Recommend a Chinese headline font for a cultural event poster.
  - Open the font preview so I can choose fonts for my slides.
  - Download Birthstone for a decorative English title in my video.
metadata:
  version: "0.11.3"
---

# AI 创作精选免费字体库

提供 78 款字体、104 个字重主文件的索引和 78 张轻量字形预览，另有 3 个待文件资料条目。Skill 自身不包含 TTF／OTF，也不预先下载整库。字体风格与使用依据见[字体目录](references/%E5%AD%97%E4%BD%93%E7%9B%AE%E5%BD%95.md)和对应说明；机器索引为 [fonts.json](references/fonts.json)。

## 用户选择字体

用户想浏览、比较或自己选择字体时，**由 Agent 主动打开 [字体预览与选择页](index.html)**，将可见页面交给用户。不要只给路径或读取 HTML 源码来代替打开页面。用户已经指定字体时直接匹配，不额外要求再选一次。

优先使用当前浏览器能力打开解析后的本地页面；也可执行：

```text
python scripts/open_preview.py
```

页面可搜索、按风格筛选、选择字重和多选。同一系列只展示一张默认字重预览，预览不会随所选字重改变；实际下载使用所选字重。用户表示选好后，Agent 从同一页面执行 `window.freeFontPreview.getSelection()`，或读取用户粘贴的选择内容／导出的 `font-selection.json`。读取、交接与本地 HTTP 备用方式见[预览与选择](references/preview-selection.md)。Agent 的测试点击不等于用户选择。

## Agent 根据创作需求选字

用户交给 Agent 自选时，提取题材、情绪、标题或正文角色、语言和字重，先查目录或查询脚本，再按需读候选说明；无需先下载字体。

```text
python scripts/list_fonts.py --style 圆体
python scripts/list_fonts.py --query 文化
python scripts/list_fonts.py --style 英文
python scripts/list_fonts.py --query 思源 --variants --json
python scripts/list_fonts.py --query 寒蝉 --weight 700 --json
```

英文文案可用“英文”筛选，或查询 Birthstone、Style Script、Sekuya。这三款不含中文字形，只用于英文内容或搭配中文字体，不替代中文正文。

用“字形特征＋气质＋适用场景”匹配需求，例如漓雨手书适合自然毛笔风格的文化标题，典迹悦动适合动感赛事标题。用实际名称、文件名或 ID 精确区分版本和字重；不把未收录的字体或另一款替代字体说成用户指定字体。

## 按需准备一个字体

先复用独立缓存、用户提供或完整仓库中同级 `font-resources/` 的同款文件。78 款已收录字体的 104 个字重主文件均配置为本仓库资源。独立安装 Skill 时，脚本根据机器索引中的真实仓库路径按需下载一个字重及随附许可。系列 ID 未指定字重时使用默认字重，具体字重 ID 可直接获取对应文件。选定 ID 后执行：

```text
python scripts/fetch_font.py <字体ID> --json
python scripts/fetch_font.py source-han-sans-cn --weight 700 --json
```

- `status: ready`：使用返回的绝对 `path` 和实际字重，连同随附许可交给当前创作工具。
- `status: official_page`：尚未登记文件或仓库资源暂不可用，打开返回的官方入口按实际页面获取。需要用户登录或同意时再交接；不改从不明镜像下载。
- `status: unavailable_offline` 或网络错误：先找用户已有的同款文件；仍不可用时告知具体情况。可提出实际可用的系统字体替代，使用时明确替代字体名称，不假装已取得原字体。

用户已提供文件时，可核对并放入独立缓存：

```text
python scripts/fetch_font.py <字体ID> --local-file <实际字体路径> --json
```

`FONT_CACHE` 覆盖缓存目录，`FONT_MIRROR` 覆盖仓库根下载地址并保留 `font-resources/` 路径。默认源为 `dayuanlog/free-font-skill` 的 `main`，配置见 `fonts.json`。缓存不在 Skill 目录中。远端文件不可用时返回原发布入口和原因，不宣称已经取得文件。一次只准备任务需要的字体或字重组合。

## 使用依据与接入

作者公开商用声明、作者授权首发和标准许可证都可作为相应用途依据，不强制所有字体采用 OFL 或另附授权书。商业设计、嵌入、修改与字体文件再分发分别查看具体说明；是否从本仓库获取由索引的 download.kind 决定，当前已收录条目均为 repository；许可字段单独记录原始授权结论，不能把资源可下载解释为允许修改、嵌入或再次分发。

将实际文件路径、字重和简短选用理由交给当前任务并继续创作。需要缓存细节、缺字或格式适配时读[字体获取与接入](references/font-usage.md)。默认不全局安装、不改名伪装字体，也不静默生成子集。自有代码和文档为 [MIT](LICENSE)，各字体遵循其各自[许可与声明](THIRD_PARTY_NOTICES.md)。
