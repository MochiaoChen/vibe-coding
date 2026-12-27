# 零基础 Vibe Coding 指南

[打开互动版](https://mochiaochen.github.io/vibe-coding/) · [从第一章开始](https://mochiaochen.github.io/vibe-coding/#1) · [全部实验](https://mochiaochen.github.io/vibe-coding/#labs) · [全书目录](https://mochiaochen.github.io/vibe-coding/#map)

第一次用 AI 写软件，要怎么说清自己想要什么？它交来一件看上去能用的作品，你怎么知道它真的做对了？

这本中文指南有 49 章、17 个动手实验。可以从头读，也可以带着一件具体的事来查。

| 你想试的事 | 从这里开始 |
| --- | --- |
| 学会打字、找文件，找回不小心关掉的通知 | [电脑使用 101](https://mochiaochen.github.io/vibe-coding/#0) · [浏览器使用 101](https://mochiaochen.github.io/vibe-coding/#B.1) |
| 用手机留下一周的跳绳记录 | [领表、保存、重开](https://mochiaochen.github.io/vibe-coding/#4.2) |
| 看同一句需求改写后，模型会做出什么不同的决定 | [提示词实验](https://mochiaochen.github.io/vibe-coding/prompt.html) |
| 查清一个坏例子究竟错在哪里 | [Bad Case 归因](https://mochiaochen.github.io/vibe-coding/#30) |
| 给要做的软件写一份能验收的说明书 | [怎样写 Spec](https://mochiaochen.github.io/vibe-coding/#41) |
| 第一次把文件夹交给桌面助手 | [准备练习材料](https://mochiaochen.github.io/vibe-coding/#45) · [WorkBuddy](https://mochiaochen.github.io/vibe-coding/#46) · [Codex](https://mochiaochen.github.io/vibe-coding/#47) |

阅读、练习和查看示例都不需要账户或 API Key。想用自己的 DeepSeek、OpenAI 等服务试跑，先从提示词实验页下载本机实验包，读完包内的说明再启动。真实调用会把输入发给你选择的服务商，可能产生费用。请勿将密钥提交到 GitHub。

## 在自己电脑上运行

使用 Python 3.10 或更高版本，在仓库根目录运行以下命令。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B work/finalize.py
.venv/bin/python -B check_site.py
```

Windows 可将第一行的 `python3` 换成 `py`，其余命令中的 `.venv/bin/python` 换成 `.venv\Scripts\python.exe`。构建完成后，直接打开 `outputs/wiki/index.html`，或解压 `outputs/Vibe-Coding-Wiki.zip` 离线使用。

## 编辑与发布

正文、互动实验、插图和练习数据保存在 [work](work) 中。各章对应的文件见[编辑说明](EDITING.md)。推送到 main 后，[发布工作流](../../actions/workflows/pages.yml) 会构建并检查站点，通过后将 `outputs/wiki` 发布到 GitHub Pages。
