# AI 创作精选免费字体库

## **让 Agent 为视频、PPT和海报选用合适的免费商用字体。**

**做 PPT、海报、图片或动画视频时，一款合适的字体，能让作品更有气质。**

**我们精选了一批免费可商用的字体，以中文为主，并补充英文字体，整理好字形预览、风格、用途和授权来源，让你的 Agent 根据创作需求选字，按需获取，并用到作品里。**

[查看全部字体预览](free-font-skill/README.md#字体图鉴) · [字体预览与选择页](free-font-skill/index.html) · [复制给 Agent](#复制给-agent) · [Skill 使用说明](free-font-skill/SKILL.md)

## 精选字体预览

| 字体与预览 | 字体与预览 |
|---|---|
| **[思源黑体](free-font-skill/references/fonts/%E6%80%9D%E6%BA%90%E9%BB%91%E4%BD%93.md)**<br>清晰中性，适合 PPT、正文和字幕<br><br>[<img src="free-font-skill/assets/previews/%E6%80%9D%E6%BA%90%E9%BB%91%E4%BD%93.webp" alt="思源黑体默认字重的深浅组合预览" width="480">](free-font-skill/assets/previews/%E6%80%9D%E6%BA%90%E9%BB%91%E4%BD%93.webp) | **[思源宋体](free-font-skill/references/fonts/%E6%80%9D%E6%BA%90%E5%AE%8B%E4%BD%93.md)**<br>典雅稳重，适合文化海报、文章和演示稿<br><br>[<img src="free-font-skill/assets/previews/%E6%80%9D%E6%BA%90%E5%AE%8B%E4%BD%93.webp" alt="思源宋体默认字重的深浅组合预览" width="480">](free-font-skill/assets/previews/%E6%80%9D%E6%BA%90%E5%AE%8B%E4%BD%93.webp) |
| **[漓雨手书](free-font-skill/references/fonts/LiyuShoushu.md)**<br>自然毛笔风格，适合文化标题和贺卡<br><br>[<img src="free-font-skill/assets/previews/LiyuShoushu.webp" alt="漓雨手书默认字重的深浅组合预览" width="480">](free-font-skill/assets/previews/LiyuShoushu.webp) | **[寒蝉全圆体](free-font-skill/references/fonts/%E5%AF%92%E8%9D%89%E5%85%A8%E5%9C%86%E4%BD%93.md)**<br>温和圆润，适合生活内容和界面短句<br><br>[<img src="free-font-skill/assets/previews/ChillRoundFRegular.webp" alt="寒蝉全圆体默认字重的深浅组合预览" width="480">](free-font-skill/assets/previews/ChillRoundFRegular.webp) |
| **[典迹悦动](free-font-skill/references/fonts/MonuYueDong-Bd2.md)**<br>力量与动感，适合赛事、促销和封面标题<br><br>[<img src="free-font-skill/assets/previews/MonuYueDong-Bd2.webp" alt="典迹悦动默认字重的深浅组合预览" width="480">](free-font-skill/assets/previews/MonuYueDong-Bd2.webp) | **[字制区喜脉体](free-font-skill/references/fonts/%E5%AD%97%E5%88%B6%E5%8C%BA%E5%96%9C%E8%84%89%E4%BD%93.md)**<br>喜悦与潮流感，适合活动海报和品牌强调字<br><br>[<img src="free-font-skill/assets/previews/%E5%AD%97%E5%88%B6%E5%8C%BA%E5%96%9C%E8%84%89%E4%BD%93.webp" alt="字制区喜脉体默认字重的深浅组合预览" width="480">](free-font-skill/assets/previews/%E5%AD%97%E5%88%B6%E5%8C%BA%E5%96%9C%E8%84%89%E4%BD%93.webp) |

[查看全部 31 款字体与预览 →](free-font-skill/README.md#字体图鉴)

想自己挑选？下载项目后打开 [字体预览与选择页](free-font-skill/index.html)，可以搜索、按风格筛选、选择字重和多选，再把结果复制给 Agent。同一系列只展示一张默认字重预览，实际获取按所选字重执行。在 GitHub 文件页点击 HTML 会看到源码；下载后双击 `free-font-skill/index.html` 即可使用，也可以让 Agent 帮你打开。

## 复制给 Agent

把下面这段提示词复制到正在创作的对话中，让 Agent 读取 Skill，再结合你的需求使用字体：

```text
请读取并使用这个免费商用字体 Skill，帮助我完成当前创作：
https://github.com/dayuanlog/free-font-skill/blob/main/free-font-skill/SKILL.md

根据我的主题、风格和用途，选择合适的字体。如果我想自己挑选，请准备并打开字体预览页，让我选择。
确定后，只获取需要的字体和字重，保留随附许可，并将字体用于当前作品。
```

也可以附上具体需求，例如：“为这份科技主题 PPT 选择清晰的标题和正文字体”“为这张文化海报选择有毛笔笔触的标题字”或“为这段动画视频选择温和、易读的字幕字体”。

## 安装与使用

项目由同级的技能目录和字体资源目录组成，可根据你的 Agent 环境选择安装方式：

- **使用完整项目**：下载或克隆仓库，把 `free-font-skill/` 作为 Skill 使用，保留同级 `font-resources/`。脚本优先复用已有资源，无需重复下载。
- **只安装 Skill**：把 `free-font-skill/` 安装到 Agent 支持的技能目录，或将其轻量技能 ZIP 上传到技能商店。选定字体后，脚本按索引从本仓库按需获取一个字重及随附许可，缓存保存在技能目录之外。

技能包只包含说明、索引、脚本、选字页面和轻量预览，不包含字体二进制、完整许可附件或开发资料。已收录的 31 款字体、44 个字重文件均在仓库资源区，选定后可以按需获取。各字体仍遵循自己的许可与声明，仓库提供文件不改变其原有使用条件。

命令相对已安装的 Skill 目录执行，Python 3.9 及以上，无第三方运行依赖：

```text
python scripts/open_preview.py
python scripts/list_fonts.py --query 思源 --variants
python scripts/fetch_font.py source-han-sans-cn --weight 700 --json
```

未指定字重时使用该系列的默认字重；例如思源黑体和思源宋体默认均为 Regular 400，各提供 7 个字重。`FONT_CACHE` 可指定持久缓存目录，`FONT_MIRROR` 可替换仓库根资源地址，镜像需保留相同的 `font-resources/` 路径。

## 项目结构

```text
free-font-skill/             可独立安装的轻量技能
  SKILL.md                  Agent 使用入口
  index.html                搜索、筛选、选择字重与多选
  references/               字体数据、选型指南、来源与授权摘要
  scripts/                  查询、按需获取、打开预览
  assets/                   轻量预览图与页面代码
font-resources/              与技能同级的字体资源
  fonts/                    已收录原字体，系列可保留子目录
  licenses/                 完整许可、版权及作者声明附件
```

另有 3 个已整理资料、待补文件的条目，见[完整字体目录](free-font-skill/references/字体目录.md)。

## 字体来源与许可

每款字体分别记录原作者、发布出处、许可或商用声明。商业设计、修改、嵌入和字体文件再分发的条件，请查看对应字体说明和原始许可。

自有代码与文档采用 [MIT](LICENSE)，各字体遵循其各自许可。详见[第三方字体与资源](THIRD_PARTY_NOTICES.md)。
