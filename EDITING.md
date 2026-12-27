# 零基础 Vibe Coding 指南 · 编辑与构建

使用 Python 3.10+，在本目录建立独立 Python 环境，安装 Markdown 和 beautifulsoup4。在本目录运行 `python3 work/finalize.py`。构建不需要 API 密钥。

- 修改中文书稿请按顺序编辑 work/computer.md、browser.md（B.1 至 B.8 独立阅读）及 first.md、second.md、skills.md、third.md、cases.md、end.md（第 16 章及附录）、dialogues.md、prompts.md、evaluation.md、product.md、xqc.md、pstack.md、spec.md、frontend.md、version.md、release.md、desk.md、workbuddy.md、codex.md、modelschool.md、transfer.md。保留两级编号，改章节结构时同步更新 data.py 和 build.py。
- work/data.py 管理短标题、章节关系、随堂题和实验入口。template 与 app.js 管理阅读页外观和交互。figure1–10.svg 是对应正文插图。
- 十七个实验均为独立 HTML，keys.html 是另附的可打印按键图解，score.html 来自 work/labs/47/训练小结.html，week.xlsx 来自 work/labs/05/一周训练.xlsx，average.html 在构建时嵌入 sheets.js 和每周空表.xlsx。metrics.html 由 metrics.tmpl 和第 27 章样本重新生成，可单独试读。work/lab_server.py 是本机实验服务，preview.py 是整站本机预览入口。不要把这两个服务放到公网。
- 生成的 outputs/wiki 目录可直接托管，入口为 index.html。outputs/本机预览 和 wiki 应并排放置。启用本机实验请用对应系统的启动脚本，退出时 Ctrl+C。
- 不同型号的可用性和计价请定期核实。模型默认值位于 prompt.html，固定服务地址位于 lab_server.py。修改后请同步更新本机实验说明并重新构建。
