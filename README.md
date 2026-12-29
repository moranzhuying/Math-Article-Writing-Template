# Math-Article-Writing

基于 `ctexart` 的 LaTeX 模板，适用于单篇数学文章、讲义和短文。正文可使用定理、习题、解答等环境，以及数学符号和交换图。需要按章组织书稿或独立习题集时，见 [Math-Note-Template](https://github.com/moranzhuying/Math-Note-Template)。

## 快速开始

1. 在 [config/metadata.tex](config/metadata.tex) 填写题名、作者与日期。
2. 在 [Content/index.tex](Content/index.tex) 替换示例文字；短文可直接写在该文件。
3. 从仓库根目录编译 [main.tex](main.tex)：使用 XeLaTeX 两遍，或运行下列 latexmk 命令。输出路径按工作区示例给出，独立使用时改为自己的构建目录。

```text
latexmk -xelatex "-outdir=../../../tmp/build/article-main" main.tex
```

摘要、目录与文献列表默认关闭，可在 [config/options.tex](config/options.tex) 中开启：

| 需要的内容 | 设置与写作位置 |
|---|---|
| 摘要和关键词 | 设置 `\ArticleAbstracttrue`，编辑 [Content/abstract.tex](Content/abstract.tex)（含英文摘要及数学主题分类示例） |
| 双栏目录 | 设置 `\ArticleContentstrue` |
| 手写文献 | 将 `\ArticleBibliographyMode` 设为 `manual`，补充[条目](Content/manual-bibliography.tex) |
| 文献库 | 设为 `biber`，填写 [references.bib](references.bib) 并在正文引用；需安装 biblatex 与 Biber |

## 模板特点与用法

- A4 单面排版；数学陈述框可跨页。定理类按节重置编号，习题独立编号；用 `\cref` 引用陈述、`\eqref` 引用公式。
- 长文可按节拆分，选择性加入导引、小结与附录；数学符号、交换图、习题与解答见[文章写作指南](docs/article-guide.md)。
- [参考文献指南](docs/bibliography.md)说明引用写法、编译顺序与模式切换。

## 示例与维护

| 想看的内容 | 入口 |
|---|---|
| 前言、两节长文、图表、定理、交换图与附录 | [完整演示](demo.tex) |
| 公式编号与交叉引用 | [公式示例](examples/equation-reference.tex) |
| 同一段正文的两种文献来源 | [手写示例](examples/manual-citation.tex)、[Biber 示例](examples/biber-citation.tex) |
| 样式、补全、提交工具与回归测试 | [维护指南](docs/maintenance.md) |

所有示例从仓库根目录编译；替换快速开始命令中的入口与输出目录即可。演示使用独立配置，日常写作无需清理测试章节。

## 边界

本模板提供单篇文档内的习题与解答。独立习题集、按章组织的书籍与分书术语管理见 Math-Note；两套模板各自维护样式组件。

## 更新日志

见 [CHANGELOG.md](CHANGELOG.md)。
