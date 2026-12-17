# PPT 风格库 · PPT Style Library

把喜欢的演示文稿放进本地文件夹，让 Codex 分析它的版式、字体和配色，再用新的内容做一套可编辑的课件。

![参考效果：Skill 概念页](skills/ppt-style-library/references/sample-2.jpg)

## 第一次使用

安装后直接在 Codex 中输入以下内容，无需准备模板。

> 使用 $ppt-style-library，按 Material Light 风格制作 3 页可编辑演示文稿，讲解如何设计课堂练习。第一页是封面，第二页展示一个案例，第三页安排一次练习。请保存到当前项目。

内置示例采用黑蓝标题、柔和投影和线性图标。可以用自己的模板替换风格。

| 案例页 | 练习页 |
| --- | --- |
| ![案例页](skills/ppt-style-library/references/sample-3.jpg) | ![练习页](skills/ppt-style-library/references/sample-5.jpg) |

## 安装到 Codex

1. 从仓库的 Releases 下载 `ppt-style-library-v1.0.0.zip` 并解压。也可以通过 Code → Download ZIP 下载源码，取出 `skills/ppt-style-library` 子目录。
2. 将包含 SKILL.md 的整个 `ppt-style-library` 文件夹复制到下列位置之一。若目标目录不存在，先创建它。已安装旧版时先备份，不要套两层同名目录。
   - macOS / Linux 个人使用：`~/.agents/skills/ppt-style-library/`。Mac 可在访达按 ⌘⇧G 输入 `~/.agents/skills/`。
   - Windows 个人使用：`%USERPROFILE%\.agents\skills\ppt-style-library\`。
   - 仅当前项目：项目根目录下的 `.agents/skills/ppt-style-library/`。
3. 在 Codex 输入 `$ppt-style-library`。未显示时重新启动 Codex，检查安装目录下是否直接包含 SKILL.md。参考 [Codex Skills 文档](https://developers.openai.com/codex/skills/)。

## 建立自己的风格库

先输入「使用 $ppt-style-library 初始化并查看我的模板库」。扫描脚本使用 Python 3.9+ 标准库，第一次运行创建下列本地目录。

```text
用户主目录/PPT-Style-Library/
├── templates/         放入自己的参考文件
│   ├── 商务汇报/      同一风格可以放多个文件
│   └── 极简教学.pptx  单个文件也可直接放入
├── profiles/          智能体分析后写入的风格卡
└── index.json         文件指纹和结构统计
```

示例名称仅用于说明。可用环境变量 `PPT_STYLE_HOME` 改变资料根目录。升级时只替换安装目录，个人资料留在原处。

**学习模板**

> 使用 $ppt-style-library 学习我新放入的商务汇报模板。请说明实际查看了哪些页，提取标题层级、图文比例和投影规则，保存成独立风格卡。

**复用风格**

> 使用 $ppt-style-library，按商务汇报风格把我提供的季度总结做成 6 页 PPTX。数字以原文为准，图表和文字保持可编辑。

**检查变化**

> 使用 $ppt-style-library 列出模板库，区分已学习、新增、更新和无法读取的文件。

## 能力边界

- 扫描在调用时执行。脚本仅登记文件变化并提取 PPTX、POTX 页面 XML 中直接写出的部分属性。主题继承、母版、排版和真实视觉效果需要智能体结合渲染结果判断。这里的学习指保存可重复使用的规则，不会训练模型。
- 可以登记 KEY、PPT、PDF、PNG、JPG、JPEG、WebP 和 HEIC。实际读取与生成取决于当前环境。原生 KEY 需要 macOS 和 Keynote。没有相应软件时可提供 PDF 或截图用于分析。缺少字体可能改变换行。
- 这是供智能体调用的 Skill。独立运行扫描脚本不会生成幻灯片。制作、预览和生图依赖所用智能体及可用工具。
- 脚本不联网。调用智能体分析资料时，请遵守所在组织的数据使用规定。不要提交私人模板、客户信息或本地索引。

## 项目文件

[运行规则](skills/ppt-style-library/SKILL.md) · [模板扫描脚本](skills/ppt-style-library/scripts/scan.py) · [内置设计规范](skills/ppt-style-library/references/material-light.md) · [风格卡格式](skills/ppt-style-library/references/profile.md)

示例使用 [Lucide 图标](https://lucide.dev/)，详见[图标许可](skills/ppt-style-library/references/LUCIDE-LICENSE.txt)。不附带字体文件或第三方商业模板。图标许可只适用于对应图标。
