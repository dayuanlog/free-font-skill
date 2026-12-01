# 字体获取与接入

本 Skill 是轻量索引、选字页面与按需获取工具。字体文件不在技能 ZIP 中，已收录的 107 个原字体文件保存在 Git 仓库的同级 `font-resources/`；字体说明和 `fonts.json` 记录实际文件名、版本、字重、来源与获取方式。

## 查询与下载

用 `scripts/list_fonts.py` 按名称、气质、风格、用途或字重筛选。确定 ID 后执行 `scripts/fetch_font.py <ID> --json`，只请求这一款字体。

脚本依次复用有效缓存、用户指定文件、同级仓库资源，然后才请求远端。标准仓库地址为 `https://raw.githubusercontent.com/dayuanlog/free-font-skill/main/`，按 `fonts.json` 内的 `resource_path` 获取原字体；原始许可另从 `license.resources` 获取。字体和许可均原子写入独立缓存。文件大小、字体格式、内部名称和字重均与索引核对。

系列 ID 默认取得默认字重；可指定 `--weight 700` 或 `--weight Bold`，也可直接使用具体字重 ID。例如 `fetch_font.py source-han-sans-cn-bold --json` 只取得 Bold，不下载整套七字重。多字重系列只提供一张默认字重预览。

新增资源需要同步推送到 GitHub；本地完整项目可直接复用资源。远端资源或许可缺失时返回原发布入口，不把预设地址说成已上线。

所有已收录条目均按 download.kind=repository 获取。只有尚未取得文件的资料条目或远端请求失败时才返回 official_page。下载结果同时提供字体说明路径和许可摘要，使用范围仍以各字体原始声明为准。

## 独立缓存

缓存不随 Skill 重装删除。`FONT_CACHE` 可指定用户自己的持久缓存，例如 `~/.workbuddy/cache/fonts/`。未设置时默认：

- Windows：`%LOCALAPPDATA%/free-font-skill/fonts/`。
- macOS：`~/Library/Caches/free-font-skill/fonts/`。
- Linux：`$XDG_CACHE_HOME/free-font-skill/fonts/`；未设置时使用 `~/.cache/free-font-skill/fonts/`。

字体按原文件名平铺保存，对应许可保存到缓存的 `licenses/`。遇到同名但版本不同的已有文件，保留原文件并提示区分缓存目录，不覆盖未知副本。仓库根下载地址可由 `FONT_MIRROR` 替换，镜像需保留 `font-resources/` 及其子路径；它不改变该字体的许可或获取类型。

## 按创作工具使用

| 创作类型 | 接入方式 |
|---|---|
| 图片、海报、封面 | 将脚本返回的真实字体路径交给排版或绘图工具 |
| 演示稿、文档 | 准备对应字体族与字重，按编辑器和导出器的能力加载，检查最终排版 |
| 网页、界面 | 先核对本款的嵌入条件，再使用正确格式、路径和 CSS 字重 |
| 视频、字幕、动画 | 将字体文件或真实族名接入渲染工具，检查成片文字 |

离线时用 `--offline` 检查缓存和同级资源，或提供已有文件。缺少所选字体时明确告知，可使用经实际确认存在的系统字体完成可逆预览并标明替代；用户要求必须使用原字体时等待取得文件，不宣称已按原字体交付。

检查实际文案的中文、英文、数字和标点覆盖。字体显示粗壮不代表另有 Bold 文件；例如典迹悦动样式名为 Bold、OS/2 为 400，沿用文件实际字形。TTF／OTF／WOFF 的转换和子集化按具体许可处理，不能只改后缀或默认套用某一种改名规则。

## 可变字体与其他格式

阿里妈妈方圆体 VF 是一个含 wght 和 BEVL 变化轴的原字体，默认字重为 200，OS/2 元数据字重为 400。可使用 --weight 500 选择轴位置；下载仍是同一个原文件，variation_settings 返回实际轴参数，创作工具需按这些参数渲染。没有生成伪造的静态字重文件。

当前 104 个字重主文件对应 107 个原始格式文件，3 个其他格式通过索引 formats 列出。默认下载器使用 TTF／OTF，网页需要其他格式时按所列原地址获取，不把格式重复计为不同字重。
