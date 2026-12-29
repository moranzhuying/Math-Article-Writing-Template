# 编写数学文章

## 从短文开始

[主文件](../main.tex)按标题、可选摘要、可选目录、正文、参考文献的顺序组装文章。日常写作只改所需文件。

1. 在[题名页信息](../config/metadata.tex)中填写题名、作者和日期。多位作者用 `\and` 分隔，单位用 `\\` 另起一行，邮箱可以放在 `\thanks` 中。
2. 如果需要摘要，将[选项](../config/options.tex)中的 `\ArticleAbstractfalse` 改为 `\ArticleAbstracttrue`。在[摘要文件](../Content/abstract.tex)中概述问题、结果和方法。`\ArticleKeywords{…}` 排关键词，数学主题分类和英文摘要按文件中的注释选用。
3. 直接在[正文入口](../Content/index.tex)的首节中写作。需要目录时将 `\ArticleContentsfalse` 改为 `\ArticleContentstrue`。目录标题通栏，条目分两栏排。
4. 在正文末尾按需加入致谢与附录。参考文献由主文件统一输出，见[文献指南](bibliography.md)。

## 组织长文

一节需要频繁单独编辑时，可以在正文入口用 `\input{./Content/1_Section/index}` 接入。应先创建相应文件，路径以编译所在的模板根目录为准。每个标题只写一次。

完整示范的[第一节](../Content/01_Test_Section/index.tex)展示了 `\section`、`\subsection` 和 `\subsubsection` 三级组织。可选的导引放在本层开头，用 `\subsection*{本节导引}` 等无编号标题。需要列入目录的小结放在本层末尾，例如 `\unnumberedsection{subsection}{本节小结}`。节内附录见该节入口，文末附录见[演示附录](../Content/Appendix/index.tex)。演示附录自带文献，启用日常文献功能时避免重复接入。

## 选择数学环境

基于 `tcolorbox` 的陈述环境按类别配色，支持跨页。定理类共用按节重置的计数器，习题另用一个按节重置的计数器。

| 类别     | 环境                                                                                                            |
| -------- | --------------------------------------------------------------------------------------------------------------- |
| 基础陈述 | `definition`（蓝）、`axiom`（靛蓝）、`hypothesis`（青）                                                         |
| 推演结论 | `theorem`（红）、`lemma`（橙）、`proposition`（紫）、`corollary`（绿）、`metatheorem`（靛蓝）、`criteria`（茶） |
| 补充说明 | `problem`（黄）、`example`（绿）、`remark`（灰）                                                                |
| 习题     | `exercise`（品红，独立编号）、`solution`（灰，题后即答）                                                        |
| 其他     | `algorithm`、`convention`、`alarm`、`comment`、`recall`、`notation`、`proof`（石板蓝灰底，省略证毕符号）、`answer`（青底）、`sketch`、`hint`、`code` |

按陈述的数学含义选环境。整理材料时核对假设、结论、证明边界、图表题注与脚注。并列等式可用 `align`、`aligned` 或 `align*` 对齐，分条可用 `enumerate` 自动编号。

## 习题与引用

```latex
\begin{exercise}{题目标题}{exr:label}
    题目内容.
\end{exercise}

\begin{solution}
    解答内容.
\end{solution}
```

例中的 `exr:label` 是完整标签。用 `\cref{exr:label}` 引用，得到带类型名的编号，如“习题 1.1”。模板将 `\autoref` 转交 `\cref`。公式用 `\eqref`，文献用 `\cite`。标签在全文唯一，改名时一并更新调用处。参看[公式引用示例](../examples/equation-reference.tex)。

## 记号与插图

常用记号见[符号库](../preamble/macros.tex)，如 `\N`、`\R` 与 `\Hom`。普通插图放在 `Figures/` 中，复杂交换图可使用 [quiver.sty](../quiver.sty) 支持的 `tikz-cd` 写法。整理交换图时逐条核对节点、箭头起讫、方向、标记和标签所在侧。
