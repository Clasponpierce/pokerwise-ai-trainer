<div align="center">

<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest">
  <img src="assets/banner.svg" width="100%" alt="Riverwise AI 扑克教练：根据你自己的手牌记录回答“为什么我在小盲位输这么多”，显示每 100 手输 38 bb，并用三根柱子展示亏损来自哪里">
</a>

<h1>Riverwise — 免费 AI 扑克教练，支持 Windows、macOS 和 Linux</h1>

<p>
Riverwise 是一款免费开源的 AI 德州扑克手牌分析工具，支持 Windows、macOS 和 Linux，在你打完牌之后，用本地大模型回答关于你自己手牌记录的问题。
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest"><img src="https://img.shields.io/github/v/release/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=7dd3fc&label=release" alt="Riverwise 最新版本" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases"><img src="https://img.shields.io/github/downloads/Clasponpierce/pokerwise-ai-trainer/total?style=flat-square&labelColor=111824&color=28354a&label=downloads" alt="Riverwise 总下载量" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/stargazers"><img src="https://img.shields.io/github/stars/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=28354a" alt="Riverwise 的 GitHub 星标数" height="20"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-28354a?style=flat-square&labelColor=111824" alt="MIT 许可证" height="20"></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-28354a?style=flat-square&labelColor=111824" alt="支持 Windows、macOS 和 Linux" height="20">
<a href="https://github.com/DISCORD_INVITE"><img src="https://img.shields.io/badge/chat-Discord-28354a?style=flat-square&labelColor=111824" alt="Riverwise 社区聊天" height="20"></a>
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Windows-7dd3fc?style=for-the-badge&labelColor=111824&logo=windows&logoColor=e8eef6" alt="下载 Windows 版 Riverwise AI 扑克教练" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-macOS-7dd3fc?style=for-the-badge&labelColor=111824&logo=apple&logoColor=e8eef6" alt="下载 macOS 版 Riverwise AI 扑克教练" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Linux-7dd3fc?style=for-the-badge&labelColor=111824&logo=linux&logoColor=e8eef6" alt="下载 Linux 版 Riverwise AI 扑克教练" height="38"></a>
</p>

<p>
<a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <b>简体中文</b> · <a href="README.th.md">ไทย</a>
</p>

<img src="assets/gifs/ai-poker-coach-ask-question.gif" width="92%" alt="AI 扑克教练演示：在 Riverwise 里输入一个关于小盲位的问题，答案随即出现，包含赢率、亏损来源图表和一手例牌">

</div>

你像问教练那样输入一个问题。Riverwise 从你自己的手牌数据库里算出答案，再由你电脑上的语言模型用大白话讲出来：先给一句结论，再给一张图，最后拿你自己打过的一手牌当例子。它是一款在牌局结束后那一个小时里用的 <b>AI 扑克教练</b>。没有悬浮窗（overlay），不读取屏幕，在一手牌进行中也绝不给任何建议。

<a id="at-a-glance"></a>
## 一览

| | |
|---|---|
| **它是什么** | 一款桌面应用，用大白话回答关于你自己德州扑克手牌记录（hand history）的问题 |
| **价格与许可证** | 基于 MIT 许可证免费开源。无需账号，没有广告，没有付费版 |
| **平台** | Windows 10 / 11（x64）、macOS 12+（Apple Silicon 和 Intel）、Linux x64（AppImage 和 .deb） |
| **AI 模型** | 可离线运行的本地 GGUF 模型，或者任意 OpenAI 兼容 API（使用你自己的密钥） |
| **你的数据** | 手牌保存在你电脑上的一个 SQLite 文件里。使用本地模型时，任何数据都不会发往任何地方 |
| **什么时候能用** | 打完牌之后。它只读取已保存的手牌记录文件，从不读取扑克客户端；牌局还在写入磁盘时，提问框会被锁定 |
| **你能得到什么** | 一个清楚的答案，配一张图和一手例牌；可以继续追问；清单形式的学习计划；每个答案的数据来源 |
| **坦白讲的局限** | AI 可能会出错。Riverwise 不是求解器（solver），它给出的数字可靠程度取决于你的样本量 |
| **版本** | 1.0.0 |

<a id="contents"></a>
## 目录

- [你可以问的十二个问题](#twelve-questions)
- [一个答案由什么组成](#anatomy)
- [数字从哪里来](#sources)
- [设置本地模型](#local-model)
- [或者使用你自己的 API 密钥](#api-key)
- [导入你的手牌](#import)
- [牌室与规则](#rooms)
- [截图](#screenshots)
- [下载与安装](#download)
- [快速上手](#quick-start)
- [Riverwise 与其他选择](#compare)
- [大家用它来做什么](#use-cases)
- [常见问题](#faq)
- [路线图](#roadmap)
- [技术栈](#built-with)
- [参与贡献](#contributing)
- [许可证与免责声明](#licence)
- [理性游戏](#responsible-play)

<a id="twelve-questions"></a>
## 你可以问的十二个问题

每个例子都由同样的三部分组成：你会怎么输入这个问题、答案的开头几行，以及这个答案是依据什么得出的。数字来自截图背后的演示数据库（48,210 手，大部分是 NL50 六人桌，即 six-max）。你看到的会是你自己的数字。

### 关于你的漏洞（leak）

<b>1 · “为什么我在小盲位输这么多？”</b>

> 你的小盲位 <b>每 100 手输 38 bb</b>。你这个级别的赢家大约输 22 bb。差距来自两个习惯：每五手牌你就有一手溜入（limp），而且别人再加注（3-bet）时你弃牌（fold）太多。

<sub>依据：NL50 的 6,120 手小盲位手牌 · 模型细读了其中 40 手 · 图表：溜入的底池 −14，面对再加注弃牌 −11，其余所有情况 −13</sub>

<img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="Riverwise 中 AI 扑克教练的回答：小盲位每 100 手输 38 bb，柱状图分别显示溜入的底池、面对再加注弃牌和其余情况，并附一手可以回放的典型 K9 手牌">

<b>2 · “我河牌跟注是不是太多了？”</b>

> 面对大额下注时，是的。最近 68 次面对四分之三底池及以上的河牌（river）下注，你跟注（call）了 37 次，其中赢了 10 次，也就是 27%。按底池赔率（pot odds）算，这么大的下注至少要赢 30% 才能保本。

<sub>依据：最近 30 天 · 你面对过的每一次河牌下注，按下注大小分组</sub>

<b>3 · “我的钱都输在哪儿了？”</b>

> 输在两个位置。小盲位每 100 手 −38 bb，大盲位每 100 手 −40 bb；其余四个位置都在赢，在 +5 到 +34 之间。整体来看你是每 100 手 −2 bb。

<sub>依据：NL50 的 36,720 手，按位置拆分</sub>

<b>4 · “别人再加注时，我是不是弃牌太多了？”</b>

> 是的。660 次面对再加注，你弃牌 449 次，占 68%。你数据库里那些赢钱的常客（reg）大约弃 55%。小盲位最严重，达到 73%。

<sub>依据：你在 NL50 主动开池的每一个底池 · 对比对象是你有 1,500 手以上数据的常客</sub>

### 关于一场牌局

<b>5 · “帮我复盘昨晚这场。”</b>

> 412 手，剔除全下（all-in）运气后输了 18.6 bb。三次河牌跟注一共亏了 31 bb；其余 409 手赚了 12.4 bb。先把这三手牌打开看看。

<sub>依据：11 月 26 日 NL50 的那场牌局 · 附三手牌</sub>

<b>6 · “这是运气差还是打得差？”</b>

> 主要是运气。你在领先的情况下全下了五次，只赢了两次，比这些局面的平均收益少了 61 bb。把这部分去掉，这一周其实是小赢的。

<sub>依据：最近 7 天 · 亮了牌的全下底池</sub>

<b>7 · “打得久了，后面是不是会打得更差？”</b>

> 是的，大约从 90 分钟之后开始。前 90 分钟你是每 100 手 +3.1 bb，之后是 −9.4 bb。后段你参与的手牌也更多了：从 22% 升到了 27%。

<sub>依据：全部牌局，以 90 分钟为界拆分</sub>

### 关于一手牌

<b>8 · “这手牌我打得很差吗？”</b>

> 错在第一步。<b>加注到 3 bb，或者弃牌</b>；让你亏掉 12.5 bb 的正是那次溜入。你溜入之后大盲位加注，剩下的牌你只能在没有位置的情况下，拿着一手很少能超过一对的牌打完。

<sub>依据：一手牌，11 月 22 日小盲位的 K♦ 9♣ · 实际打法 −12.5 bb，翻牌前（preflop）弃牌 −0.5 bb</sub>

<img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="AI 扑克手牌分析：Riverwise 逐条街讲解一手牌，小盲位 K9，先溜入、再跟注、最后弃牌，并把输掉的 12.5 bb 与翻牌前直接弃牌做对比">

<b>9 · “帮我找出更多类似的手牌。”</b>

> 还有 37 手：小盲位，拿着 K 或 Q 配弱踢脚（kicker），溜入，然后跟注对方的加注。这些牌一共输了 204 bb。

<sub>依据：同样的 6,120 手小盲位手牌，按相同的打法线路搜索</sub>

### 关于下一步

<b>10 · “帮我做一个学习计划。”</b>

> 两周，五个步骤。<b>先从溜入改起</b>：它让你亏得最多，也最容易改。

<sub>依据：上面关于小盲位的回答 · 计划是一张清单，每次导入后 Riverwise 会自动勾掉它能核对的步骤</sub>

<img src="assets/gifs/ai-poker-study-plan.gif" width="100%" alt="AI 生成的扑克学习计划：在 Riverwise 里点击追问标签“帮我做一个学习计划”，变成一张五步清单，第一步已被勾选">

<b>11 · “我可以升到 NL100 了吗？”</b>

> 还不行。NL50 的 36,720 手里，你是每 100 手 −2 bb。如果把小盲位降到赢家能做到的 −22，你大约会到 +0.7。做完计划之后再问一次。

<sub>依据：NL50 的 36,720 手 · 上面的小盲位数字和各位置表格</sub>

<b>12 · “跟上个月比有什么变化？”</b>（四周后提问）

> 有两点。你在小盲位溜入的比例从 20% 降到了 6%，这个位置现在每 100 手输 29 bb，而不是 38 bb。你的河牌跟注没有变化。

<sub>依据：最近四周与之前四周的对比</sub>

有一个问题它不会回答：“这手牌我现在该怎么打？”Riverwise 要等牌局结束后才能看到手牌。详见[牌室与规则](#rooms)。

<a id="anatomy"></a>
## 一个答案由什么组成

每个答案都由同样的五部分组成，顺序也一样，几秒钟就能读完。

1. <b>先给一句话。</b>你问的那个数字，用大号字显示：“你的小盲位每 100 手输 38 bb。”
2. <b>原因，分两小点。</b>讲的是习惯，用大白话。除非你自己先用，否则不出现数据缩写。
3. <b>一张图。</b>最多三根柱子。重要的两根有颜色，其余是灰色。
4. <b>一手你自己的牌。</b>从你自己数据库里挑出的典型例子，带“回放”（Replay）链接。
5. <b>接下来可以问什么。</b>三个追问标签，例如“那我应该怎么加注？”或“帮我做一个学习计划”。

问题会一直保留在左侧列表里，所以下个月你问“有什么变化”时，关于小盲位的那串对话还在。

<a id="sources"></a>
## 数字从哪里来

语言模型擅长解释，不擅长计数。Riverwise 把这两件事分开来做。

1. 你的问题会被转换成筛选条件：位置、级别、日期、局面。
2. Riverwise 用普通的数据库查询，从你的数据库里算出数字。这一步不经过模型。
3. 从符合条件的手牌中挑出最多 40 手，交给模型完整阅读。
4. 模型拿到这些数字和手牌，写出答案。

在任意答案下方打开 <b>来源</b>（Sources），就能看到具体用了什么：统计了多少手、模型读了多少手、用了哪些筛选条件，以及有多少手被发送到网上（使用本地模型时为零）。

<img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Riverwise 中 AI 扑克答案的来源：统计了 6,120 手小盲位手牌，模型读了 40 手，0 手发送到网上，并列出筛选条件和其中三手牌">

<b>AI 可能会出错。</b>统计数字是准确的，因为它们是实打实数出来的。解释和建议则是模型写的，可能出错，样本小的时候最常见。如果筛选出的手牌少于 500 手，答案第一行就会说明这一点。“你这个级别的赢家”这类对比只使用你自己数据库里的对手：没有共享数据库，没有数据挖掘（datamining）得来的手牌，也没有求解器。

<a id="local-model"></a>
## 设置本地模型

本地模型是默认选项。它在你自己的电脑上运行，下载完成后不再需要联网，你的手牌永远不会离开这台机器。

1. 打开 <b>模型</b>（Model，即窗口右上角的胶囊按钮）。
2. 保持选中 <b>本地模型</b>（Local model）。下载入门模型（约 4.9 GB），或者选择 <b>使用其他 GGUF 文件</b>（Use another GGUF file），挑一个你已有的模型。
3. 提一个问题。第一次回答会慢一些，因为模型需要先加载。

Riverwise 支持本地 GGUF 模型。这种格式的指令（instruct）模型应该都能用；模型越大，答案写得越好，占用的内存也越多。

| 你的电脑 | 合适的模型大小 | 预期效果 |
|---|---|---|
| 8 GB 内存，无独立显卡 | 3–4B，4-bit（约 2.5 GB） | 答案较短，慢但能用 |
| 16 GB 内存，无独立显卡 | 7–9B，4-bit（约 5 GB） | 默认配置。每秒输出几个字 |
| 显存 8 GB 及以上的显卡 | 7–9B，4-bit 或 6-bit | 快 |
| 显存 16 GB 及以上的显卡 | 12–14B 及更大 | 快，而且解释质量最好 |

以上只是粗略参考，不是基准测试。“模型”页面会显示在你电脑上的真实速度。

<img src="assets/gifs/local-llm-or-api-key-switch.gif" width="100%" alt="扑克用本地大模型：在 Riverwise 里切换可离线运行的本地 GGUF 模型和你自己的 OpenAI 兼容 API 密钥">

<a id="api-key"></a>
## 或者使用你自己的 API 密钥

如果你的电脑跑本地模型太慢，或者你想用更大的模型，可以让 Riverwise 连接你已经在付费使用的 API。它支持 OpenAI 兼容的 API，包括运行在你自己局域网里的服务器。

1. 打开 <b>模型</b>（Model），选择 <b>你自己的 API 密钥</b>（Your own API key）。
2. 填入接口地址（例如 `https://api.example.com/v1`）、模型名称和你的密钥。密钥保存在操作系统的钥匙串里，而不是保存在文件里。
3. 像之前一样提问。顶部的胶囊按钮现在会显示 *Your API key · online*（你的 API 密钥 · 在线）。

会发送给该服务商的内容：你的问题、统计出的数字，以及最多 40 手文本形式的手牌，其中玩家昵称会替换成位置标签。不会发送的内容：你的数据库、与本次问题无关的战绩，以及你没在提问时的任何内容。费用由你直接付给服务商；Riverwise 既不加价，也不抽成。

<a id="import"></a>
## 导入你的手牌

Riverwise 读取扑克客户端保存到磁盘上的手牌记录文本文件。

1. 打开 <b>你的手牌</b>（Your hands，即左侧栏底部显示的手牌数量）。
2. 选择客户端保存手牌记录的文件夹，或者直接把文件拖进窗口。
3. 然后就不用管了。Riverwise 会监视这个文件夹，每场牌局的文件静止 10 分钟后才会导入，所以牌局要在结束之后才会出现，而不是在进行中出现。只要被监视的文件夹里还有文件正在写入，提问框就会锁定：你打牌期间不会给出任何答案。

<img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="在 Riverwise 中导入扑克手牌记录：PokerStars 和 Winamax 的监视文件夹、拖入的文件、数据库里的 48,210 手牌，以及手牌记录文件的拖放区域">

1.0.0 版本支持读取 PokerStars、Winamax、iPoker、888poker 和 WPN 文本格式的无限注德州扑克（No-Limit Hold'em）现金局（cash game）手牌记录。锦标赛和奥马哈（Omaha）已列入[路线图](#roadmap)。

<a id="rooms"></a>
## 牌室与规则

Riverwise 是一款牌局结束后用的学习工具。它不读取扑克客户端的窗口或内存，不在牌桌上显示任何东西，也不会在一手牌进行中给出建议。它只处理已保存的文件，客户端旁边不运行任何东西，这对任何扑克工具来说都是稳妥的默认做法。

不过，能用什么工具最终仍由牌室决定，各家规则不同，而且会变。截至撰写本文时（2026 年末）：

| 牌室或平台 | 在客户端旁运行的第三方工具 | 对 Riverwise 意味着什么 |
|---|---|---|
| GGPoker | 禁止一切第三方软件；从 2026 年 12 月 1 日起客户端会检测此类软件 | 打牌时绝不要开着它。打完之后能否用外部软件研究你导出的手牌，由牌室说了算 |
| PokerStars | 只允许其公开名单上的工具。Riverwise 是新软件，不在名单上 | 打开 Riverwise 之前先关闭客户端，并先查看那份名单 |
| CoinPoker | 禁止 HUD、数据追踪软件（tracker）、求解器和训练软件（自 2026 年 6 月起） | 同 GGPoker |
| WPT Global | 禁止一切第三方软件 | 同 GGPoker |
| partypoker | 禁止 tracker HUD，手牌记录也受到限制 | 你可能没有可以导入的内容 |
| Winamax、iPoker、888poker、WPN / ACR | 据报道允许使用 tracker。我们未能在官方页面上确认这一点 | 牌局结束后的学习属于低风险情况。但还是请自行核实 |

使用任何工具之前（包括本工具），请先阅读牌室自己的规则。另外，不要把一手你还在打的牌输入 Riverwise 或任何其他助手：那就是实时辅助（real-time assistance），几乎所有牌室都明令禁止。

<a id="screenshots"></a>
## 截图

<table>
<tr>
<td width="50%"><img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="Riverwise 提问页面：AI 扑克教练关于小盲位亏损的回答"><br><sub><b>提问。</b>一个问题，一个答案。</sub></td>
<td width="50%"><img src="assets/screenshots/ai-poker-study-plan-checklist.png" width="100%" alt="Riverwise 计划页面：五步清单形式的 AI 扑克学习计划"><br><sub><b>计划。</b>可以逐项勾掉的学习计划。</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="Riverwise 手牌页面：用 AI 逐条街分析一手扑克牌"><br><sub><b>手牌。</b>一手牌，逐条街讲解。</sub></td>
<td><img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Riverwise 来源页面：统计的手牌数、模型读过的手牌数和使用的筛选条件"><br><sub><b>来源。</b>这个答案用了哪些数据。</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Riverwise 导入页面：扑克手牌记录文件夹和拖放区域"><br><sub><b>你的手牌。</b>文件夹和文件。</sub></td>
<td><img src="assets/screenshots/local-llm-poker-model-or-api-key.png" width="100%" alt="Riverwise 模型页面：可离线运行的本地大模型或你自己的 API 密钥，附隐私说明"><br><sub><b>模型。</b>本地运行，或用你自己的密钥。</sub></td>
</tr>
</table>

<a id="download"></a>
## 下载与安装

| 系统 | 下载 | 安装 |
|---|---|---|
| <b>Windows 10 / 11</b>（x64） | [Riverwise-Setup-1.0.0-x64.exe](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [便携版 zip](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | 运行安装程序，或者解压后启动 `Riverwise.exe` |
| <b>macOS 12+</b>（Apple Silicon 和 Intel） | [Riverwise-1.0.0-universal.dmg](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | 打开磁盘映像，把 Riverwise 拖进“应用程序”文件夹 |
| <b>Linux</b>（x64） | [AppImage](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [.deb](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | 对 AppImage 执行 `chmod +x` 后运行，或者执行 `sudo apt install ./riverwise_1.0.0_amd64.deb` |

校验和见[发布页面](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest)上的 `SHA256SUMS.txt`。

<b>系统要求</b>

- 64 位系统：Windows 10 或 11、macOS 12 或更高版本，或者较新的 Linux 发行版。
- 使用本地模型最低需要 8 GB 内存；16 GB 用起来更从容。显卡不是必需的。
- 应用本身约占 400 MB 磁盘空间，另需 2.5 到 9 GB 存放模型文件。
- 只有下载模型、使用 API 模式和每日检查更新时才需要联网，其中检查更新可以在应用菜单里关闭。

<a id="quick-start"></a>
## 快速上手

1. <b>安装 Riverwise</b>，打开 <b>你的手牌</b>（Your hands）。把它指向扑克客户端保存手牌记录的文件夹。
2. <b>选择模型。</b>下载入门模型、选择你自己的 GGUF 文件，或者填入 API 密钥。
3. <b>提问。</b>从“我的钱都输在哪儿了？”开始，然后顺着答案下方的追问标签继续问。

<a id="compare"></a>
## Riverwise 与其他选择

截至撰写本文时（2026 年末）。产品会变化，做决定之前请查看它们的官网。

| | Riverwise | GTO Wizard（分析与 AI 功能） | 把手牌粘贴给通用聊天机器人 |
|---|---|---|---|
| 读取你的整个手牌数据库 | ✅ 在你自己的电脑上 | 你上传到该服务的手牌 | 只有你粘贴进去的内容 |
| 数字由数据统计得出，而不是由模型写出 | ✅ | ✅ 基于求解器 | ❌ |
| 求解器级别的策略 | ❌ 不是求解器 | ✅ | ❌ |
| 可离线使用 | ✅ 使用本地模型时 | ❌ 网页服务 | 取决于聊天机器人 |
| 开源 | ✅ MIT | ❌ | 取决于聊天机器人 |
| 价格 | 免费 | 付费，有免费档 | 免费或付费 |

如果你想知道求解器在某个局面下会怎么打，请使用基于求解器的训练工具；Riverwise 不会告诉你。Riverwise 回答的是另一个问题：“在我自己的手牌里，我反复在做什么，让我一直亏钱？”对于现在靠电子表格加聊天机器人来学习的玩家，它是一个免费的替代方案：统计工作它来做，手牌也一直留在你自己的电脑上。

<a id="use-cases"></a>
## 大家用它来做什么

- <b>面向微级别和小级别的 AI 扑克教练。</b>请真人教练的费用比你打的买入还高。Riverwise 免费回答你的前一百个问题。
- <b>用 AI 离线做手牌分析。</b>本地模型意味着无需上传、无需账号、无需订阅。在火车上用笔记本电脑也能用。
- <b>处理扑克手牌记录的本地大模型。</b>如果你已经在跑 GGUF 模型，把 Riverwise 指向其中一个，数据库、筛选条件和提示词都由它来处理。
- <b>用大白话找出扑克漏洞。</b>直接问“我的钱都输在哪儿了”，不用自己做报表、看数据表。
- <b>扑克学习计划。</b>把任何一个答案变成一张清单，它会根据你接下来的牌局自动核对。
- <b>牌桌旁什么都不运行的赛后复盘。</b>打牌时只开客户端，关掉客户端之后再学习。

<a id="faq"></a>
## 常见问题

<details>
<summary><b>Riverwise 免费吗？</b></summary>

免费。Riverwise 基于 MIT 许可证免费开源，无需账号，没有广告，也没有付费版。运行本地模型不花一分钱。如果你改用 API 密钥，则按实际用量向你自己的服务商付费。
</details>

<details>
<summary><b>有没有能离线使用的 AI 扑克教练？</b></summary>

有。Riverwise 在你自己的电脑上运行本地 GGUF 模型，所以没有网络也能回答。只有下载模型文件时需要联网一次。
</details>

<details>
<summary><b>我可以一边打牌一边用 Riverwise 吗？</b></summary>

不可以。Riverwise 是牌局结束后使用的工具：被监视文件夹里的手牌记录文件还在写入时，它会锁定提问框，并在最后一手牌结束 10 分钟后才导入这场牌局。向任何工具询问一手你还在打的牌该怎么打，都属于实时辅助，几乎所有牌室都禁止这样做。
</details>

<details>
<summary><b>PokerStars、GGPoker 等扑克平台允许使用 Riverwise 吗？</b></summary>

这取决于牌室，而且规则会变，所以请先阅读牌室自己的说明页面。截至撰写本文时（2026 年末），GGPoker、CoinPoker 和 WPT Global 禁止在客户端旁运行第三方工具；PokerStars 只允许其公开名单上的工具（Riverwise 是新软件，不在名单上）；partypoker 禁止 tracker HUD；据报道 Winamax、iPoker、888poker 和 WPN / ACR 允许使用 tracker。Riverwise 从不在牌桌上运行，但这并不意味着它可以凌驾于牌室规则之上。详见[牌室与规则](#rooms)。
</details>

<details>
<summary><b>用 AI 分析扑克手牌算作弊吗？</b></summary>

如果是在牌局结束后分析你自己的手牌，就不算：那是学习，就像跟教练一起过手牌一样。如果软件在一手牌进行中给你建议、替你打牌，或者使用你没打过的手牌，那就是作弊。这些 Riverwise 一样都不做。
</details>

<details>
<summary><b>Riverwise 会上传我的手牌记录吗？</b></summary>

不会。手牌存储在本地的 SQLite 文件里，使用本地模型时任何数据都不会离开你的电脑。没有账号，也没有遥测。如果你切换到 API 密钥，你的问题、统计出的数字和最多 40 手牌（玩家昵称已替换为位置标签）会发送给你选择的服务商，不会发往其他任何地方。
</details>

<details>
<summary><b>哪些 AI 模型能搭配 Riverwise 使用？</b></summary>

Riverwise 支持本地 GGUF 模型和 OpenAI 兼容的 API。本地使用时，在 16 GB 内存的电脑上，70 亿到 90 亿参数、4-bit 量化的指令模型是不错的默认选择。
</details>

<details>
<summary><b>在本地运行扑克 AI 需要什么配置的电脑？</b></summary>

最低 8 GB 内存，16 GB 比较从容；不需要显卡。有一张显存 8 GB 及以上的显卡，回答会快很多。如果你的电脑太慢，可以改用 API 密钥。
</details>

<details>
<summary><b>AI 会出错吗？</b></summary>

会。数字是从你的数据库里统计出来的，所以是准确的；但解释和建议由语言模型写出，可能出错，尤其是在样本较小的时候。请把答案当作一条需要回到自己手牌里核实的线索，而不是最终结论。
</details>

<details>
<summary><b>Riverwise 是求解器吗？它会给出 GTO 答案吗？</b></summary>

不是。Riverwise 不求解任何东西，也不声称给出博弈论最优（GTO）打法。它描述的是你做了什么、频率多高、代价多大，并把这些与你自己数据库里赢钱的对手做比较。
</details>

<details>
<summary><b>Riverwise 能读取哪些手牌记录？</b></summary>

1.0.0 版本支持读取以文本形式保存的 PokerStars、Winamax、iPoker、888poker 和 WPN 格式的无限注德州扑克现金局手牌记录。它需要客户端写入磁盘的文件；不会从屏幕上抓取任何内容。
</details>

<details>
<summary><b>为什么不直接把手牌粘贴给聊天机器人？</b></summary>

只看一手牌的话，当然可以。但聊天机器人只能看到你粘贴的内容，你的统计数据它只能去猜；Riverwise 会从你打过的每一手牌里统计数字，挑出值得细读的手牌，并把它们留在你的电脑上。
</details>

<a id="roadmap"></a>
## 路线图

- [x] 用大白话提问、追问标签、学习计划
- [x] 针对单手牌的问题
- [x] 每个答案都附数据来源
- [x] 本地 GGUF 模型和 OpenAI 兼容 API
- [ ] 锦标赛（MTT 和 SNG），筹码量以大盲数计
- [ ] 底池限注奥马哈（Pot-Limit Omaha）
- [ ] 更多手牌记录格式
- [ ] 两个时间段并排对比
- [ ] 将答案导出为 Markdown 或图片
- [ ] 西班牙语、阿拉伯语、印地语、中文和泰语界面

<a id="built-with"></a>
## 技术栈

- **[Tauri 2](https://tauri.app)** 和 **Rust**：用于应用本体、导入器和数据查询
- **SQLite**：手牌数据库，就是你磁盘上的一个文件
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)**：内置的本地 GGUF 模型运行时
- **TypeScript**：用于界面

<a id="contributing"></a>
## 参与贡献

欢迎提交 Bug 报告、手牌记录解析器、提示词改进和翻译。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)；安全问题请通过 [SECURITY.md](SECURITY.md) 报告。变更记录见 [CHANGELOG.md](CHANGELOG.md)，界面规范见 [design/DESIGN.md](design/DESIGN.md)。

<a id="licence"></a>
## 许可证与免责声明

Riverwise 基于 [MIT 许可证](LICENSE)发布。

Riverwise 是一个独立的开源项目，与 PokerStars、GGPoker 或任何扑克牌室均无关联；相关名称归其各自所有者所有。“OpenAI 兼容”仅指一种 API 格式；Riverwise 与任何 AI 公司均无关联。本 README 中的示例数字仅作说明之用。

<a id="responsible-play"></a>
## 理性游戏

真钱扑克只面向成年人：年满 18 岁，或达到你所在地的法定年龄。坐上牌桌之前先定好上限并严格遵守。如果打牌不再让你觉得有趣，可以向 [BeGambleAware](https://www.begambleaware.org)、[GamCare](https://www.gamcare.org.uk) 以及美国的 1-800-GAMBLER 寻求免费帮助。在某些国家和地区，真钱在线扑克受到限制或属于违法；Riverwise 是一款学习工具，仅供在打牌合法的地方使用。

---

<sub>如果 Riverwise 帮你找到了一个漏洞，给仓库点个 star，就能让更多玩家发现它。</sub>

<sub><b>关键词：</b>AI 扑克教练、免费 AI 扑克教练、德州扑克 AI 手牌分析、用 AI 分析扑克手牌、德州扑克手牌记录分析、扑克复盘、赛后复盘、本地大模型扑克、GGUF 扑克助手、离线扑克教练、扑克漏洞分析、扑克学习计划、底池赔率、翻牌前范围、资金管理、无限注德州扑克现金局、免费开源扑克软件（Windows、macOS 和 Linux）。</sub>
