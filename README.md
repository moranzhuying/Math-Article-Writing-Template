# Math-Article-Writing-Template

一个面向数学文章与短文写作的 LaTeX 模板，基于 `ctexart` 构建，内置统一的定理环境体系、数学符号库与交换图支持。它是 [Math-Note-Template](https://github.com/Work/moranzhuying/Math-Note-Template)（`ctexbook` 版）的 article 简化版：面向单篇文章、讲义、短文等较短文档，不设独立习题集，但保留习题/解答环境供正文内嵌使用。

## 目录结构

```
.
├── main.tex              # 主文件：汇总前言、正文各节与后记
├── preamble/             # 样式组件：layout / environments / references / macros / toc
├── quiver.sty            # 交换图支持（q.uiver.app 导出，封装 tikz-cd）
├── commit.py             # 一键提交脚本（Python，Windows 可直接运行）
├── commit.sh             # 一键提交脚本（Bash 版，兼容）
├── update_cwl.py         # 从 preamble/macros.tex 自动生成 TeXStudio 补全（可选）
├── Content/                  # 内容目录
│   ├── Preface/              # 前言：全书结构、更新记录、记号说明
│   ├── 01_Test_Section/      # 正文测试节（三级嵌套示例）
│   │   ├── index.tex         #   本节汇总：\section + intro + 各小节
│   │   ├── intro.tex         #   本节导引（紧随 \section 之后）
│   │   ├── 01_Test_Subsection/  # 小节：index.tex + intro.tex + 段落文件 + Summary/
│   │   ├── Summary/          #   本节小结（置于各小节之后）
│   │   └── Appendix_Test_A/  #   节内附录
│   ├── 02_Test_Section/      # 正文测试节
│   └── Appendix/             # 后记：术语对照表、参考文献
└── Figures/                  # 插图目录
```

## 模板特点

### 1. 中文文章排版

使用 `ctexart`（10pt / A4 / oneside），几何边距左右 1.5cm、上下 2cm，适合中文数学文章、讲义与短文。

### 2. 统一的定理环境体系

基于 `tcolorbox` 预置 22 种环境，按类别配色、可跨页断行（定理类共用节编号，习题独立编号）：

| 类别     | 环境                                                                                                            |
| -------- | --------------------------------------------------------------------------------------------------------------- |
| 基础陈述 | `definition`（蓝）、`axiom`（靛蓝）、`hypothesis`（青）                                                         |
| 推演结论 | `theorem`（红）、`lemma`（橙）、`proposition`（紫）、`corollary`（绿）、`metatheorem`（靛蓝）、`criteria`（茶） |
| 补充说明 | `problem`（黄）、`example`（绿）、`remark`（灰）                                                                |
| 习题     | `exercise`（品红，独立编号）、`solution`（灰，题后即答）                                                        |
| 其他     | `algorithm`、`convention`、`alarm`、`proof`（石板蓝灰底，不排 ∎）、`answer`（青底）、`sketch`、`hint`、代码块                     |

每个环境带独立学术配色与顶边色条，视觉统一且易于区分。

环境的类型由该条内容在论证中的角色决定，不要为了配色或编号需要而升降格——不要把 `example` 改写成 `theorem`，也不要把原本独立的 `proof` 并入正文；假设与结论的区分须完整保留，一句陈述、一个图表标题、一条脚注都不遗落。环境内的并列显示公式合并进一个 `align` / `aligned` / `align*`，不并排多个 `\[ \]`；有序列举一律用 `enumerate`，不手写编号。

### 3. 智能引用

`hyperref` + `cleveref`：`\cref` / `\autoref` 自动带类型名（显示"定义 1.1"而非"1.1"），中英文引用名均已配置。

标签在整份文档内唯一，不要改动已被引用的标签名，确需改名时同步更新全部引用处；引用一律通过 `\cref` / `\autoref`，不硬编码编号。引文保留来源的 cite key 与文献定位（页码、定理号等），不凭记忆补出年份、DOI 或作者拼写。

### 4. 交换图支持

`quiver.sty` 封装 `tikz-cd`，可直接使用 q.uiver.app 导出的交换图，支持弯曲箭头、路径缩短与多种箭头样式。

从外部素材改写时，箭头—节点型数学图（交换图、范畴图、拉回/推出方块等）一律用 `tikz-cd` 重建，不用截图或图片替代；保留节点次序、每条箭头的起讫、标签及其所在侧与箭头样式。普通插图优先从清晰来源裁取，结构简单的图形用普通 TikZ 重绘。

### 5. 预置数学符号库

内置代数 / 几何 / 分析三大类常用记号，如 `\N \Z \Q \R \C`、`\Hom \End \Aut`、`\coker \coim \tor`、`\GL \SL \SO`、`\closure \interior` 等，面向抽象代数、范畴论与线性代数写作。

### 6. 内容分层管理

正文按 section、subsection、subsubsection 三级嵌套，每层目录用 `index.tex` 汇总，逐级 `\input`。每节附带 `intro.tex`（本节导引）、`Summary/`（本节小结），每小节带 `intro.tex`（本小节导引）、`Summary/`（本小节小结）以及可选的节内附录 `Appendix_Name/`，将文档拆分为小文件，便于维护与复用。

**导引与小结分处两端**：导引放在本层最前，小结放在本层最后。`Summary/` 目录只放小结内容，不放 `intro.tex`。导引用纯星号标题、不进目录（本节导引 `\subsection*{本节导引}`，本小节导引 `\subsubsection*{本小节导引}`）；小结不占编号但进目录，用 `\unnumberedsection{<级别>}{<标题>}`（`preamble/toc.tex` 模块 VIII），例如 `\unnumberedsection{subsection}{本节小结}`。

> ctexbook 版的章、节、小节在此分别对应节、小节、段（subsubsection）。定理与习题仍按节编号，如「1.1」。

### 7. 双栏目录

基于 `multicol` 重定义 `\tableofcontents`：标题通栏、目录内容双栏排版，减少目录占用页数；PDF 书签正常保留。正文无需额外改动，照常写 `\tableofcontents` 即可。

## 测试计划

模板内置两个测试节（`Content/01_Test_Section`、`02_Test_Section`），按复杂度从低到高验证：

| 轮次  | 复杂度 | 测试项目                                                                                            |
| --- | --- | ----------------------------------------------------------------------------------------------- |
| 第一轮 | 基础  | 正文文字与列表、基础公式（equation/align/gather）、核心定理环境、习题/解答、单图与单表插入、四种引用（\ref / \autoref / \cref / \eqref） |
| 第二轮 | 进阶  | 公式进阶（multline/cases/矩阵/subequations/\tag）、其余定理环境、并排图、多列表格、脚注、超链接、嵌套列表、多标签引用                     |
| 第三轮 | 交换图 | tikz-cd 交换图：张量积泛性质、五引理                                                                          |

## 更新日志

详细更新记录见 [CHANGELOG.md](./CHANGELOG.md)。

## 使用

### 编译

用 XeLaTeX 编译 `main.tex` 即可：

```bash
latexmk -xelatex main.tex
```

新增小节时，在 `Content/` 的 section 目录下建 subsection 目录，再在其中放入段落文件。每层建 `index.tex` 汇总，并在上一级用 `\input` 引入。

### 习题环境

习题与解答环境保留，供正文内嵌使用（题后即答）：

```latex
\begin{exercise}{题目标题}{exr:label}
    题目内容.
\end{exercise}

\begin{solution}
    解答内容.
\end{solution}
```

习题使用独立编号（`exercisecount`，如「习题 1.1」），与定理环境互不干扰，可直接 `\autoref{exr:label}` 引用。

### 脚本工具

#### `commit.py` / `commit.sh` — 一键提交

脚本检查改动后依次暂存、提交并推送到 GitHub。没有改动时跳过。

```bash
python commit.py "提交说明"    # Python 版（推荐，Windows 直接可用）
bash commit.sh "提交说明"      # Bash 版（兼容）
```

不写提交说明则默认「更新文章」。推送走 SSH（GitHub 443 端口已配置）。

#### `update_cwl.py` — TeXStudio 补全同步（可选）

从 `preamble/macros.tex` 的数学符号库（[模块 VI]）自动提取 `\newcommand` / `\renewcommand`，生成 TeXStudio 的 `custom.cwl` 补全条目。修改符号库后运行一次即可，TeXStudio 重启后生效。

```bash
python update_cwl.py                      # 写入默认路径
python update_cwl.py "自定义路径.cwl"     # 指定输出路径
```

## 边界

- 只管文章、讲义、短文等单篇文档；不设独立习题集，不承担书籍体量与术语表。
- 本目录的 `preamble/` 与 `Learning/LaTeXTemplate/Math-Note` 不是同一组，跨模板不直接覆盖。
- 依赖 TeX Live（XeLaTeX）；本模板的 `commit.py` 是独立工具，与笔记仓库的 `commit.py` 不同源。
