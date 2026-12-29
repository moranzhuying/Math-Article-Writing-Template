# 参考文献

## 选择来源

在 [config/options.tex](../config/options.tex) 修改已有的 `\ArticleBibliographyMode` 定义，只选一个值。根据原始出版信息核对作者、题名和引用位置。

| 值 | 何时使用 | 内容位置 |
|---|---|---|
| `none` | 默认草稿，暂时不列文献 | 正文中也先不使用文献引用 |
| `manual` | 少量固定条目 | [手写条目](../Content/manual-bibliography.tex) |
| `biber` | 复用数据库并按引用顺序列出 | [文献库](../references.bib) |

**手写模式**。将 `\newcommand{\ArticleBibliographyMode}{none}` 中的 `none` 换成 `manual`，在条目文件中取消示范行的注释并填写真实信息。只写 `\bibitem{引用键}` 和条目内容，外层环境由模板创建。

**数据库模式**。改用 `biber`，将核对后的条目写入文献库。正文用 `\cite{引用键}` 或 `\cite[页码]{引用键}`。默认使用数字标注。文献库初始只有说明注释，可借助[独立数据库](../examples/citation.bib)查看格式。

文献标题由 `\ArticleBibliographyTitle` 指定，两种文件路径分别由 `\ArticleManualBibliographyFile`、`\ArticleBibliographyFile` 指定。[主文件](../main.tex)已调用一次 `\PrintArticleBibliography`，开启目录时检查文献条目只出现一次，点击后落在文献标题附近。

## 编译与排查

从仓库根目录编译。手写和无文献模式用 XeLaTeX 两遍。数据库模式需安装 biblatex 与 Biber，依次执行 XeLaTeX、Biber、XeLaTeX、XeLaTeX。使用 latexmk 时显式选择 XeLaTeX。

```text
latexmk -xelatex "-outdir=../../../tmp/build/article-citation" examples/biber-citation.tex
```

上例按完整工作区的相对位置指定输出目录，独立工程请换成本地构建目录。切换模式时用新目录，避免混读旧的辅助文件。

- 引用显示问号时，先对照引用键和文献条目，再查日志。手工运行 Biber 时，将 `--input-directory`、`--output-directory` 都指向该次 XeLaTeX 输出目录，最后传入不带扩展名的任务名，如 `main` 或 `biber-citation`。
- 文献为空时，确认条目已经填写，正文确实引用了相应的键。可对照[手写示例](../examples/manual-citation.tex)和[数据库示例](../examples/biber-citation.tex)。
- [完整演示](../demo.tex)自行接入附录里的手写文献，不读取日常文章的文献开关。验证日常设置请编译 `main.tex`。
