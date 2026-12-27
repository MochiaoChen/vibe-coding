## 第四十章　pstack，怎样让下一次少操一点心

### 40.1　同样一句「导出成功」，你信哪一个

设想你在排练前一天收到三条工作汇报。

> **甲**　已完成日历导出，程序运行无报错。
>
> **乙**　我用生成日历的程序，算出本月共四场，合计六小时。
>
> **丙**　我把交给你的文件重新打开，按北京时间读出了这四行。你看最后一行，18:30 开始，20:30 结束。文件里没有邀请对象。我没往任何人的手机上导入。

乙比甲具体。丙又比乙多走了几步。如果写出文件时忘记换算时区，前两场都写成了上午十一点，乙说的每一个字仍然成立。丙让你能拿原公告一行行比，还划出了验证到哪里为止。

Lauren Tan 在 [pstack 的自述](https://github.com/cursor/plugins/tree/main/pstack)里把速度和深入理解放在一起讲。想让多个 AI 放手去做，先弄清楚一个 AI 在什么条件下能交出你信得过的东西。把乙的做法同时跑五十遍，五十封漂亮的汇报会让人更难注意到十一点。

这里按 pstack 0.15.51 的本地版本讲，项目会继续更新。它是一套给编程助手用的工作方法、技能和原则。一个技能告诉助手怎样完成一类工作，一条原则帮助它在几条路里做选择。你不用安装它才能用这一章。读到英文名，可以顺手定位[相应的指南](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md)。本书讲的五项能力和第 12 章说的流利度是教学上的归纳。

我会给第一次用 AI 的人一道很小的练习。把「交给我一个正确的日历」改成两句话。

> **我**　四场都在晚上，最后一次提前半小时开始，散场时间不变。请从交付的文件里重新读出逐场起止时间，我要对着三条通知核。

第一句在说怎样算过，第二句在说凭什么相信它过了。拿掉第一句，看到四行漂亮的时间，仍可能不知道该查哪儿。拿掉第二句，做事的人很容易把「打算写进去」和「确实写进去了」混在一起。

### 40.2　把问题往深处追一层

初学者常常担心自己在浪费模型的时间，第一句话就替它把方案选了。报一个真问题原本只需要十几个字，「我妈一直看的是旧的排练时间」。转眼变成「请搭建一个实时同步的数据库」。后一句每个词都专业，消息反倒少了。

我喜欢借用 pstack 里的三个动作。下面是模拟对话。

> **我**　先用你的话讲讲我想解决什么。我给家里发过三月排练安排，昨天又改了一次，她说日历上还是旧时间。
>
> **AI**　你希望她知道最近一次排练改到了几点。我还不知道她拿到的是你发过一次的文件，还是一个以后会更新的日历地址。

这是 [in-your-own-words](https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md)。复述后允许你纠正目标。比如你根本不希望她的日历自动变化，你怕的是她没看到通知，想让她确认收到了。

> **我**　如果只许教我一个会改变做法的词，你挑哪个？给一个跟我们很像的例子，也告诉我哪里不一样。
>
> **AI**　我会挑「订阅」。导入文件像拿到一张印出来的课表，订阅更像每天去看公告栏。不过日历软件不一定在你刚贴上通知时就去看，所以订阅也不能证明她已经知道。

这是 [reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) 的一种用法。选一个改变设计的概念，借相邻领域理解它，再把类比靠不住的地方挑出来。以后听到「分享」，你会追问，对方拿到的是一份副本，还是以后仍能看到变化的入口？

> **我**　先把这一次查扎实。一个经常替社团排练的人会找哪三件原始材料？找到了，怎样独立核对？
>
> **AI**　找到首次发出的附件、最后改期的原话和她正在看的那条日程。比对活动日期、来源日历和时区。先排除她看的是旁边另一份旧日历。若缺原附件，就无法断言它当时写错了。

这是 [sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) 的方向。把已有工作做深。走到这一步，问题也许只值一个电话。如果下学期每周都出同样的事，再考虑长期安排。

### 40.3　三个人都说改一个地方，三件事差得很远

接着第 6.3 节的藏书工具做。书架上有两本《老城》，一本是你自己的，一本是朋友寄放的。叔叔借走一本，屏幕写着「《老城》已借出」。点另一本，也写着已借出。

先按原做法追一次。搜索按书名匹配，借出按钮把书名交给登记表，登记表里只有「老城，已借」。你把显示名称改成《老城（寄放）》可以暂时过关。下次收到第三本，同样的工作又来了。

现在换一张纸。让书架上每一册都有自己的编号。搜索「老城」还会得到两行，借出时只交 017，018 留在架上。按书名查「有哪本」，按册号查「在谁手里」。两种查法可以同时存在。

围绕这件事，pstack 里几条听上去很像的原则会把工作带向不同地方。

| 如果眼下遇到的是 | 原则 | 实际改变的决定 |
| --- | --- | --- |
| 还没写第一行程序 | Foundational Thinking | 先列最常问的两句话，选「每册一条」的记录方式 |
| 只有取书单写错，账本里已经有册号 | Laziness Protocol | 改取书单读错的字段即可，不用请人重做账本 |
| 计划在三处叠加新的书名判断 | Subtract Before You Add | 查清那两份过期的借阅名单还有谁读，能撤掉的先撤掉 |
| 过去只管书目，今天开始要管每一册 | Redesign from First Principles | 假设第一天就知道要借还，重新画书目与馆藏的关系，再决定旧数据怎样搬 |
| 楼上一个窗口、楼下一个窗口各写了一遍借出规则 | Model the Domain | 两个窗口都向同一份借还规则问可不可借 |
| 为查一册状态要同时读五个文件、记住三个开关 | Minimize Reader Load | 在一处给出当前借用人和状态，删掉需要人脑拼接的几套暗号 |

那第一行跟最后一行是不是矛盾？一个让你多区分两种东西，一个让你少记一点。试着把书名和册号合成一个字段。看上去少了一列，下一位接手的人却得背住名字后面的括号什么时候表示寄放，什么时候只是书名的一部分。**少记住几件隐情**，往往比少写几行更实在。

### 40.4　坏数据在哪里拦，旧办法什么时候撤

给书加了册号，旧表里偏偏有一行只写《老城》。导入时搜到两册。让人选，还是替他挑第一册？这是第一次真正要用到边界的地方。

**Boundary Discipline。** 从外面拿进来的东西，先核对身份、格式和必要条件。遇到重名又缺册号的旧记录，单独列作待核。等人确定是哪一册，再交给后面的借还程序。这样打印收据、统计数量和显示详情的三个地方就不用各猜一遍。换一个不可信的输入来源，还要在新入口检查。

**Type System Discipline。** 看看这张表能不能同时写下「仍在架上」和「被张某借走」。两个可独立打勾的框很容易得到这个答案。改成只能选择「在架」或「借出给某位读者」，借出又必须带人，许多矛盾连填都填不进去。程序内部也可以用不同形状的数据表示两种情况。第 44 章的单支话筒会进一步简化，直接由借用人有没有值推知状态。

**Migrate Callers Then Delete Legacy APIs。** 旧办法接受一个书名，新办法要求册号。谁还在用旧办法？扫码器、柜台、批量导入，还有平时看不见的月末清点脚本。列出这些调用者，逐一改成传册号，跑完旧任务，核实没有用处以后才撤旧入口。在一个人能完整控制的练习项目里，可以一次交齐。对外服务有别人的版本、升级时间和承诺，单方面删掉入口会让别人停工。

**Outcome-Oriented Execution。** 搬迁的终点写成「按书名仍能找到两册，两个柜台各自能借走正确的一册，月末账和旧账能逐笔对回，没人再靠书名猜借的是哪一本」。允许中间有临时对照表。等最后一批待核资料清完，撤掉谁都不想长期维护的过渡路径。若有旧记录永远无法分清，就保留未知和原始证据。赶进度不能替它编一个册号。

**Make Operations Idempotent。** 管理员点一次借出，网络没有回音，同一次请求又来了一遍。一本书只能借出一次，可收据到底应显示「已借，失败」还是「你刚才已经借成功」？第 41.3 节用五次操作把这道容易写漏的题拆开。能防止库存变成负数，仍然可能答错这道题。

### 40.5　修了两次以后，先把第三个补丁放下

假设提示出来了，柜台打印的收据却始终少最后一行。第一次把底部空白加大，第二次换了字号，都不管用。现在让 AI 把这两次共同相信的事写出来。

> **我**　我们两次都在假设最后一行已经送到了打印机，只是没印出来。有什么办法在它到达打印机以前看一眼？

假设这次把程序交给打印机的内容存了一份，里面只有三行。换字号这条路可以先停了。再往前查，屏幕的第四行来自单独的「备注」，导出的地方只取了前三行订单。这时才有一个经得住复查的修法。以下六条原则都能用同一张收据练习。

| 原则 | 给同伴看什么 |
| --- | --- |
| Attack the Premise | 两次改法共有的前提，以及出打印机以前就缺一行的证据 |
| Fix Root Causes | 备注在输入里、预览里、交给打印机的文件里分别长什么样，指出第一次消失的位置 |
| Sequence Work into Verifiable Units | 先打印含备注的一单，再试空备注，再换一台旧机器。每一步都能单独判定 |
| Test Behavior, Not Implementation | 验证纸面有没有那行「带纸质稿」，内部换了排版方法，这道题依然成立 |
| Prove It Works | 真实机型打印出的纸。手头没机器，就把结论停在导出文件这一层 |
| Explain the Number | 说清「快了两秒」是按钮到预览、交给队列，还是整张纸掉下来。用同一批长短单据比较 |

再加一个容易骗过自己的动作。在副本里故意让备注漏一次。这套检查还能不能亮红灯？测试一辈子只见过好收据，你还不知道它认不认得坏收据。

想追旧代码，先分开两种问题。[how 和 why 的练法](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/03-understand.md)很适合这里。为什么程序只打印三行？若你问的是怎么运行到这一步，就沿输入查到交给打印机的那一份文件。若你问的是当初谁决定不印备注、是为了隐私还是纸费，就要查当时的决定、变更和评审。眼前有一句「只取前三行」，不能据此还原作者的心思。找不到就把动机留空。

### 40.6　给几个人同一套题，有三种用意

给朗读社的节目单做大字版。让三个人上手，有时是为了找设计，有时是为了赶工，有时是为了挑毛病。pstack 的[设计工作方法](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/04-design.md)对这几类工作有不同安排。

**找设计。** 这类场合会看到 arena。三个人拿同一批节目，独立做三版。甲按时间，乙按演员，丙只显示下一场。请后台催场的人和台下看节目的观众分别用一遍，选一份做底稿，再试着加进另一版最有用的东西。别把每份最显眼的部分全留下。把上台顺序和演员索引塞在同一块小屏上，两件原本做对的事可能一起变难了。

这里会碰见 **Experience First** 和 **Exhaust the Design Space**。后台的人手里抱着一箱道具，他需要远远看一眼下一个名字。先用这个场景淘汰要点三次的方案。没有成熟做法可借时，再拿两三种真的能用的原型来选。对于已确定的一个错别字，根本不必组织设计比赛。

**赶工。** 这类分发会看到 swarm。六十分段录音可以各自转写，先把一段从头做到尾，校对说话人、时间和听不清的地方。**Separate Before Serializing Shared State** 会改变文件安排。让每人交一份以片段号命名的结果，最后由一个人按时间汇总。这样不用六个人轮流抢同一张表。库存恰好相反。真只有一支话筒，发给每人一张各自独立的「在库」清单，会借出去六次。

**挑毛病。** 这类独立审查会看到 interrogate。请另一个人想办法推翻「同名演员永远不会被弄混」，也给他一份同名、同节目、不同场次的虚构材料。请他交出能重现的步骤。只说「可能有风险」还不足以让团队重写登记表。

长任务还有两项约束。**Guard the Context Window** 让负责汇总的人只收取决定所需的片段号、原句、分歧和出处，需要时找回原件。别把六十份全文同时倒进最后一段对话。**Never Block on the Human** 提醒你，某位演员名字还没确认，也可以先排一份明确标着「待确认」的私下样张、校对其他五十九段。它没有赋予任何人代签、公开名单或额外花钱的权力。

### 40.7　第三次提醒 AI 时，要改哪样东西

第 11.4 节说过把反复有效的做法存成技能。pstack 还提供了一个很好的反问。假设你已经两次把练习通知错发到正式群里，值得写一条「发送前务必仔细检查」吗？

我会先从练习版拿掉发送能力，保留一个模拟发件箱。这叫 **Encode Lessons in Structure**，把教训放到下一次犯错的路上。沿着[纠正的方法](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md)往下想，能让错误根本发生不了，就用结构解决。办不到，试试让错误的组合填不进去。还办不到，至少给出能指出改法的检查，或留一道以后每次都能跑的行为测试。只有「这封拒绝信有没有让人难堪」一类确实需要判断的事，才值得保存文字说明和正反两封样信，留给人复核。

另一个常用原则是 **Build the Lever**。做完四场日历，发现自己反复数日期、加分钟、核地点。把重复劳动交给一小段检查程序，让另一个人拿旧文件也能跑。至于场地变化时要不要通知全体成员，仍让负责人决定。练习包 27 号目录的核对脚本和第 44 章的借还测试都能拿来试这件事。

到这里，[24 条原则](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/08-principles.md)都已经在一件具体的工作里出现过了。书合上以后，试答一道题。

> 我把三月日历发给大家以后，有人说时间错了。AI 计划把所有场次统一往后挪八小时。你只来得及拦一句，会说什么？

我的第一句是「把原通知、发出的文件里那一行、对方屏幕上的时间和他所在的时区并排放给我看」。发现文件里是按世界统一时间记录、屏幕上其实已换回北京时间，我就不会让它再挪八小时。下次换成价格里含不含税、运动成绩是总秒数还是分秒、库存是实物数还是可借数，你还能想起先对一次含义，这就是第 12 章里讲的流利度。

在项目里用这些原则时，试着只写一句复盘。「一开始我准备做什么，看到哪件事以后改了主意，谁能用什么办法检查这次判断。」答不上来，哪怕说对了全部英文名字，这次也还没用上它们。

### 40.8　轮到你做决定，二十四个现场

先看题目。你准备让 AI 接下来做什么？说出会改变哪个决定，再看一种答法。一个问题可能用上好几条原则，每题只挑一条。点英文名可以查原文。

| 发生了什么 | 一种答法 | 原则与书中的例子 |
| --- | --- | --- |
| 午餐统计只有合计数错了，AI 想换整套订餐程序。 | 先按原来的订单把错数重算出来。若只有合计重复加了配送员的一份，改这一处，保留旧账作对照。 | [Laziness Protocol](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md) · 第 40.3 节 |
| 一个人可以参加三场比赛，你的名单里一人只有一行，成绩怎么填？ | 先问最常查的是哪场比赛谁赢了。把选手与每次参赛分开，一次参赛留一条记录。 | [Foundational Thinking](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-foundational-thinking/SKILL.md) · 第 40.3 节 |
| 排班工具只管白班，现在要管夜里十一点到次日三点。 | 假设第一天就有夜班，重画一次起止日期和时刻。找一班跨月的旧安排，再决定怎么迁移。 | [Redesign from First Principles](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-redesign-from-first-principles/SKILL.md) · 第 40.3 节 |
| 搜索连换两次排序，第一条永远是同一本旧书。 | 先让这次新结果带一个试验标记。屏幕根本没出现标记，就先查它在显示哪份结果。 | [Attack the Premise](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md) · 第 40.5 节 |
| 报名系统已有三套「算人数」的办法，准备再加一套。 | 先查每一套还在给谁算。删掉已停用的入口后，只给仍在用的统计加必要规则，拿三张旧报表复核。 | [Subtract Before You Add](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md) · 第 40.3 节 |
| 下一位同事要记住四个开关的先后，才知道最后会发给谁。 | 在发出前直接列出实际收件人和入选理由。让同事只看这页说出哪一个人不该收到。 | [Minimize Reader Load](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md) · 第 40.3 节 |
| 搬家脚本显示全部文件已复制，旧工作区还每天有人往里写。 | 核对验收到底是「复制过一次」还是「所有新稿已在新库流转」。先跟一份新稿走到底，再决定何时关闭旧入口。 | [Outcome-Oriented Execution](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-outcome-oriented-execution/SKILL.md) · 第 40.4 节 |
| 售票员说只要按两下就能查票，可门口的人一手举伞一手牵孩子。 | 用真的姿势试，看看能否单手把码留在屏幕上。按钮数量不能说明两只手够不够。 | [Experience First](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-experience-first/SKILL.md) · 第 40.6 节 |
| 要让没有乐理基础的人找到唱错的位置，团队只想到换波形颜色。 | 让人分别试一句一句回放、点歌词回听、看时间轴定位。先看谁能找到那两个音，再谈配色。 | [Exhaust the Design Space](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-exhaust-the-design-space/SKILL.md) · 第 40.6 节 |
| 每版都要用半小时查两百张图片缺不缺编号。 | 先留一组漏一张、重一张、总数不变的材料。做个能读编号、列差异的脚本，拿这组考它。 | [Build the Lever](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md) · 第 40.7 节 |
| 确认订单、出库单、退款页面对「还能退几件」各有一套理解。 | 共同列出买、退、取消退货的先后，再让三个页面读同一个结果。拿中途撤回的订单逐一对账。 | [Model the Domain](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · 第 40.3 节 |
| 有人把体重写成「70kg」，有人只填「70」，统计结果忽高忽低。 | 先在导入入口核对单位，缺单位且无明确约定的单独退回。内部统计只接收单位已确定的值。 | [Boundary Discipline](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · 第 40.4 节 |
| 表里经常出现「已取消」和「仍等付款」同时为真。 | 先确认业务上两者确实互斥，再改成选其一。保存时也要拦住矛盾组合，不能只改前台。 | [Type System Discipline](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-type-system-discipline/SKILL.md) · 第 40.4 节 |
| 付款后网络断开，再按一次会怎样？ | 先用虚构订单在测试环境弄丢一张回执。重送原编号查原结果，检查只有一笔扣减。别拿真实付款试。 | [Make Operations Idempotent](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-make-operations-idempotent/SKILL.md) · 第 41.3 节 |
| 改用秒保存音频时长，播放器没问题，月报突然长了六十倍。 | 找齐读旧时长的调用者，包括平日不运行的月报。拿同一段两分钟音频逐处验证，再退掉旧格式。 | [Migrate Callers Then Delete Legacy APIs](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · 第 40.4 节 |
| 四个人写不同章节，却天天排队等同一个排版文件。 | 把正文拆成可独立写入的文件，交给一次统一排版。书名和章号仍从同一目录来。 | [Separate Before Serializing Shared State](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) · 第 40.6 节 |
| 程序打印出「备份成功」，现在能把它当作可恢复的证据吗？ | 在另一个空位置恢复一次，按原路径打开带附件的记录。保住原件，确认附件也能读。 | [Prove It Works](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) · 第 40.5 节 |
| 姓氏少一横，AI 要把所有相同的字自动替换掉。 | 对照原表、读取结果、导出文件和最终字体，先找第一次变形的位置。全局替换可能同时改坏原本正确的姓名。 | [Fix Root Causes](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md) · 第 40.5 节 |
| 一个月后才能交第一版排班系统，此前只有一张首页图。 | 把本周交付缩成一人报名、占一席、重开后仍能查到。下一轮再做取消，逐步增加规则。 | [Sequence Work into Verifiable Units](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md) · 第 40.5 节 |
| 换排版工具，旧检查因为内部函数改名全部报错，收据却完全相同。 | 留一道从订单生成收据、检查成品内容的题。再故意删一行，确认检查真能发现它。 | [Test Behavior, Not Implementation](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) · 第 44.5 节 |
| 改动后「导入快十倍」，新日志里却没有保存那一步。 | 用同一份名单，从选中到重新打开读到全部记录都计时。另记预览耗时，别混作一项。 | [Explain the Number](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-explain-the-number/SKILL.md) · 第 40.5 节 |
| 新会话需要查两封邮件，上一位助手准备塞进一整年的邮件。 | 只取相关原句、日期、来源和仍有争议的前后文。留可回查原件的定位，不把整箱材料交出去。 | [Guard the Context Window](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md) · 第 40.6 节 |
| 校长还没批准公布名单，下午的排版要停吗？ | 用假名排一版供内部看。公开、签字、真实材料的处理继续等有权限的人决定。 | [Never Block on the Human](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-never-block-on-the-human/SKILL.md) · 第 40.6 节 |
| 已经第三次提醒「没有附件不许显示已附上」。 | 让程序只在检测到实际附件时显示那句话。拿一个有文件名却没传完的例子，看看它会不会误报。 | [Encode Lessons in Structure](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) · 第 40.7 节 |
