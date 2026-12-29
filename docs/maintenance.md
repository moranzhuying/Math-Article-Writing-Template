# 文章模板维护与验证

## 文件职责

[日常入口](../main.tex)先加载选项，再加载[共享导言区](../preamble/article-setup.tex)，最后读入题名信息。[演示入口](../demo.tex)自带作者和前后文配置。

| 组件 | 职责 |
|---|---|
| [layout.tex](../preamble/layout.tex) | 页面、字体、标题和基础宏包 |
| [environments.tex](../preamble/environments.tex) | 陈述框、配色、习题及编号 |
| [bibliography.tex](../preamble/bibliography.tex) | 文献后端、标题和目录落点 |
| [references.tex](../preamble/references.tex) | 交叉引用与中文名称 |
| [macros.tex](../preamble/macros.tex) | 数学符号 |
| [toc.tex](../preamble/toc.tex) | 目录和无编号小结 |

保持导言区加载顺序。更新文章公共样式时，同时复查使用这些组件的应试习题册。书籍和课件的同名文件有不同实现。

## 编译检查

从本仓库根目录运行。示例使用完整工作区的构建父目录，独立使用时可换为其他已有目录。需要 Python、PyMuPDF、XeLaTeX 与 Biber。可用 `--xelatex` 和 `--biber` 指定程序位置。

```text
python -X utf8 -B tests/check_bibliography.py ../../../tmp/build
```

[验证脚本](../tests/check_bibliography.py)检查公式标签、无文献模式、两种文献来源和完整演示的附录。文献检查覆盖目录记录、PDF 可点击区域、实际目标页和标题位置。

| 入口 | 演示内容 | 编译步骤 |
|---|---|---|
| `examples/equation-reference.tex` | 公式编号、引用与无文献模式 | XeLaTeX 两遍 |
| `examples/manual-citation.tex` | `\cite`、手写 `\bibitem` 与文献目录链接 | XeLaTeX 两遍 |
| `examples/biber-citation.tex` | 与手写模式共用正文，改用 `examples/citation.bib` | XeLaTeX → Biber → XeLaTeX 两遍 |

完整演示另含列表、基础与多行公式、矩阵、定理和证明、习题、图表、脚注、交换图和多标签引用。自动检查通过后，仍应查看这些版面的行距、分页和图形是否完整。

## 编辑器补全

[update_cwl.py](../update_cwl.py) 从符号库模块 VI 提取命令。先指定独立的输出文件检查条目，例如 `python -X utf8 update_cwl.py ../../../tmp/build/article-preview.cwl`。省略路径会更新用户的 TeXStudio 补全文件。更新前备份已有内容，更新后重启编辑器。

## 提交与推送

[Python 脚本](../commit.py)与 [Bash 脚本](../commit.sh)会暂存整个工作区的改动、提交并推送，省略提交说明时使用“更新文章”。先检查 `git status --short --branch`、`git diff --cached` 和远程配置。确认全部内容都属于本次提交且需要推送后，才使用 `python -X utf8 commit.py "docs(article): 更新写作说明"` 或相应 Bash 脚本。文章版不支持笔记版的路径筛选和自动日志参数。
