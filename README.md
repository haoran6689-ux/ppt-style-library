# PPT 风格库 · PPT Style Library

把喜欢的演示文稿交给 Codex，提取其中的版式、字体和配色。下一次换一份内容，仍能沿用同一套设计规则。

[**下载 v1.0.0 安装包**](https://github.com/haoran6689-ux/ppt-style-library/releases/download/v1.0.0/ppt-style-library-v1.0.0.zip)　 ·　[查看完整五页 PDF](docs/gallery/Material-Light.pdf)　 ·　[安装到 Codex](#安装到-codex)　 ·　[建立自己的风格库](#建立自己的风格库)

![Material Light 封面，黑蓝标题跨过灰白分界，蓝色副标题条带有柔和投影](docs/gallery/final-1.png)

## 一套风格，五种版式

这组画面来自《Skill 技能包》的 Keynote 成品。它用五页讲清一个概念，再把概念变成一道课堂练习。点击图片可以放大，或直接[翻阅完整课件](docs/gallery/Material-Light.pdf)。

| 02　概念页 · 先读一句定义 | 03　案例页 · 用熟悉的事解释新概念 |
| --- | --- |
| ![左侧定义，右侧蓝色工具箱](skills/ppt-style-library/references/sample-2.jpg) | ![红烧牛肉与流程、标准、工具三段说明](skills/ppt-style-library/references/sample-3.jpg) |
| 工具箱把“技能包”具象化。蓝色定义单独占一行，下面两段分别说明如何整理、何时调用。 | 圆形裁切呼应碗沿。右边用三个问题引导讨论，先做什么、做到什么程度、需要哪些工具？ |
| **04　结构页 · 先找必需项** | **05　练习页 · 把方法用起来** |
| ![SKILL.md 蓝条和三个可选文件夹](docs/gallery/final-4.png) | ![设计样张和三步实操](skills/ppt-style-library/references/sample-5.jpg) |
| 蓝色横条把必需的 SKILL.md 单独提出来。下方三行对齐，方便逐个查找可选目录的用途。 | 左侧给出版式样张，右侧列出操作。学员能一边看样张，一边写出自己的排版规则。 |

当前内置 **Material Light** 一套风格。上面展示的是这套风格的五种页面布局。导入自己的模板后，可以分别建立商务汇报、产品介绍、课程教学等风格卡。

## 设计理念

### 把最重要的信息留给第一眼

试着把下面两页缩小，先看哪几个字最醒目。两版使用相同的主图和构图，调整集中在文字层级。

| 初稿 · 标题和小标题使用同一字重 | 定稿 · 主标题加重，正文退到深灰 |
| --- | --- |
| ![精修前的案例页](docs/gallery/before-3.jpg) | ![精修后的案例页](skills/ppt-style-library/references/sample-3.jpg) |

在这张案例页上，第一眼读到“大厨怎样教 AI 学徒做红烧牛肉？”，第二眼沿着蓝色小标题找到流程、标准和工具，最后才需要读具体步骤。即使坐在教室后排，也应当能先分辨出这三层关系。

### 让每个视觉元素承担一项任务

| 设计选择 | 这套课件怎么做 | 换成自己的模板时看什么 |
| --- | --- | --- |
| 字体层级 | 960 × 540 pt 画布上，内页大标题 35–50 pt，分段标题 21–24 pt，正文 17–20 pt | 缩小页面后，标题和解释还能分开吗？ |
| 色彩 | 暖灰白 `#F2F2F0` 作底，近黑 `#111216` 写标题，蓝色 `#1D46F2` 标出重点，深灰 `#3E434F` 写正文 | 去掉强调色后，信息顺序仍然清楚吗？ |
| 图文关系 | 工具箱解释抽象概念，文件夹展示内部结构，练习页给出可观察的样张 | 去掉这张图，听众会少理解什么？ |
| 投影和图标 | 主图用柔影突出前后关系，正文不加阴影。分段需要快速扫读时才加入同系列线性图标 | 哪些元素需要参与分组，哪些装饰可以删掉？ |

这些数值只适用于本例。学习其他模板时，优先保留原稿的比例、字重与阅读顺序。详见 [Material Light 设计规范](skills/ppt-style-library/references/material-light.md)。

## 用自己的内容试一次

安装后，把下面一段直接发给 Codex。

```text
使用 $ppt-style-library，按 Material Light 风格做 3 页可编辑课件。
主题是“如何把一次会议变成行动清单”。
第 1 页用一个问题开场。第 2 页对照两种写法：
“尽快整理反馈”和“小林周五前整理 10 条反馈，交给项目组”。
第 3 页请学员改写一句自己的会议记录。
保留可编辑文字，检查投影时的可读性，保存到当前项目目录。
```

想检验风格能否复用，可以把第二页换成一段更长的案例。观察标题是否仍然突出，正文是否还能轻松阅读，图片是否留出了足够空间。把不满意的地方写成具体规则，例如“正文放不下时先拆页，保留原有字号”。

<details>
<summary><strong>查看三种常用任务的提示词</strong></summary>

**学习一套新模板**

> 使用 $ppt-style-library 分析我放入的年度汇报模板，挑出封面、图表和结论页。逐页标出参考页码，把确定的排版规则与推测分开记录。

**同一段内容比较两种构图**

> 使用 $ppt-style-library，保留文案和色彩，分别做一页左图右文和一页大图配短标题的样稿。先给我看两版，再继续整套演示。

**把个人反馈写入风格卡**

> 这套课件保留现有图文位置。把大标题加重，辅助文字调成灰色，蓝底页保证足够对比。检查换行后，只更新这套风格的文字规则。

</details>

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
