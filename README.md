# dayuanlog/free-font-skill

给 AI 创作准备的精选免费商用字体库。按风格、气质和用途选字，浏览真实字形，再按需取得字体，用于海报、图片、演示稿、文档、网页或视频。

**28 款字体、41 个字重文件、28 张轻量预览，另有 3 个待补文件的资料条目。** 每款字体的使用条件和来源分别记录。

[字体预览与选择页](index.html) · [Skill 使用入口](free-font-skill/SKILL.md) · [字体图鉴](free-font-skill/README.md#字体图鉴) · [字体目录](free-font-skill/references/字体目录.md) · [来源与许可](free-font-skill/THIRD_PARTY_NOTICES.md)

## 项目结构

```text
free-font-skill/             可独立安装到 Agent 的轻量技能
  SKILL.md
  index.html                搜索、浏览、选字重与多选
  references/               字体数据、选型指南、来源与授权摘要
  scripts/                  查询、获取单个字重、打开预览
  assets/                   轻量预览图与页面代码
font-resources/              技能引用的字体资源，与技能同级
  fonts/                    可再分发的原字体；系列可保留子目录
    思源黑体/                7 个 OTF 与原 LICENSE.txt
    思源宋体/                7 个 OTF 与原 LICENSE.txt
  licenses/                 其他字体的许可全文和作者声明
```

## 两种使用方式

**下载完整仓库**：将 `free-font-skill/` 作为 Skill 使用，保留同级 `font-resources/`。脚本优先复用本地字体资源，无需再次下载。

**只安装 Skill**：把 `free-font-skill/` 上传到 Agent 技能商店，或安装其轻量 ZIP。选定字体后，脚本按索引从本仓库的 `main/font-resources/` 下载所需的一个字重，并同时获取随附许可；缓存保存到技能目录外。技能 ZIP 不含字体、完整许可附件或开发资料。

仅明确允许再分发的字体进入仓库资源区。其他字体仍保留风格、预览、使用说明和原发布入口，由 Agent 按返回页面获取，也可复用用户已有文件。没有本库镜像不等于不能用于商业设计。

## 浏览和使用

> 使用 free-font-skill，打开字体预览页，让我为这张海报选择字体。选好后按所选字重准备字体，接入当前项目。

下载后双击 [选字页面](free-font-skill/index.html)，可搜索、筛选、选择字重、多选、复制给 AI 或导出 JSON。同一系列只展示一张默认字重预览，下载按实际所选字重执行。GitHub 文件页中的 HTML 为源码，可在本地打开或使用静态网站托管。

命令相对已安装 Skill 的目录执行，Python 3.9 及以上，无第三方运行依赖：

```text
python scripts/list_fonts.py --query 思源 --variants
python scripts/fetch_font.py source-han-sans-cn --weight 700 --json
python scripts/fetch_font.py source-han-serif-cn --json
```

思源黑体默认 Regular 400，可选 250、300、350、400、500、700、900；思源宋体默认 Regular 400，可选 250、300、400、500、600、700、900。各有一张深浅组合预览。

`FONT_CACHE` 可覆盖缓存目录，`FONT_MIRROR` 可覆盖仓库根资源地址，镜像应保留 `font-resources/` 的相同目录。中文及文件名中的 `#` 自动编码。

资源地址按本项目 `dayuanlog/free-font-skill` 配置；**首次提交并推送 main 后远端下载才会生效**。发布前可使用完整项目中的本地资源。

## 许可

自有代码与文档采用 [MIT](LICENSE)。字体各自遵循其许可证或作者声明；商业设计、修改、嵌入和文件再分发分别查看对应说明，详见[第三方字体与资源](THIRD_PARTY_NOTICES.md)。
