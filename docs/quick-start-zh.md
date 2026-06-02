# 快速开始

这份文档帮助第一次接触这个 demo 的人快速跑起来，并知道每一步该看什么。

## 1. 这份插件解决什么问题

它不是业务插件，而是“教学插件”。

它的目标是把下面这些问题都做成现成例子：

- 飞书文本怎么发
- 飞书富文本 `post` 怎么发
- 飞书图片、文件、音频、视频怎么发
- 飞书新版卡片怎么发
- 飞书模板卡片怎么发
- 飞书卡片回调怎么接
- AstrBot 在插件层把收到的飞书消息解析成了什么样子

## 2. 先从哪里看起

推荐阅读顺序：

1. `README.md`
2. `main.py`
3. `services/base_lark_service.py`
4. `services/help_service.py`
5. 你当前最关心的某一个 `send_*.py` 或 `receive_*.py`

## 3. 为什么要拆成很多 service 文件

因为这份 demo 的目标是教学，而不是压缩代码体积。

每种消息类型都拆成一个独立文件，有几个好处：

- 新手找例子很快
- AI 找例子也很快
- 你要复制某一类逻辑时，不容易带上无关代码
- 你改某个消息类型时，影响面更清楚

## 4. 先跑哪些命令最容易理解

推荐顺序：

1. `/lark_demo_help`
2. `/lark_send_text`
3. `/lark_recv_text`
4. `/lark_send_post`
5. `/lark_recv_post`
6. `/lark_send_card_json`
7. `/lark_recv_card_callback`

## 5. 两步式接收怎么理解

以图片为例：

1. 先执行 `/lark_recv_image`
2. 插件把“当前会话下一条图片消息交给图片示例 service 处理”记下来
3. 你再发送一张真正的飞书图片
4. 插件输出这条图片消息被 AstrBot 解析后的结果

这套模式同样适用于文件、音频、视频和卡片回调。

## 6. 模板卡片为什么默认不能直接发送

因为示例代码里故意保留了占位符，避免把作者自己的飞书模板 ID 写死在公开 demo 里。

你需要自己修改：

- `services/send_card_template_service.py`
- `services/send_interactive_content_service.py`

然后填入你自己的：

- `TEMPLATE_ID`
- `TEMPLATE_VERSION_NAME`
- `TEMPLATE_VARIABLE`

## 7. 如果我要把它改成自己的业务插件

建议你这样做：

1. 先保留 `main.py` 的总体结构
2. 删除你用不到的 service 文件
3. 把你自己的业务逻辑放进新的 service 文件里
4. 如果涉及卡片回调，沿用 `ReceiveCardCallbackService` 的读取方式
5. 如果涉及发送卡片，优先照着 `SendCardJsonService` 或 `SendCardTemplateService` 改
