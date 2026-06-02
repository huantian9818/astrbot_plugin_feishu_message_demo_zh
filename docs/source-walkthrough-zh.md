# 逐文件中文导读

这份文档按文件解释这套 demo 的职责分工，帮助你快速定位“某一类能力应该看哪里”。

## 根目录文件

### `metadata.yaml`

这里定义了插件名称、显示名称、版本、作者、支持平台和 AstrBot 版本范围。

### `main.py`

这是整个插件的总入口。

它负责四件事：

1. 实例化所有 service
2. 注册所有命令
3. 处理“两步式接收”的消息分发
4. 处理 `card.action.trigger` 卡片回调入口

如果你想知道“一个 AstrBot 插件是怎么接命令的”，先看这里。

### `README.md`

这是给人和 AI 看的总览文档。

## `services` 目录

### `base_lark_service.py`

这是所有 service 的公共基类。

这里放了：

- 平台校验
- 组件收集
- JSON 格式化
- 路径和文件大小格式化
- 原始飞书消息类型读取
- 公共事件摘要输出
- 接收示例的统一接口定义

如果你要新增一种消息类型，通常都要先看这个文件。

### `receive_registry_service.py`

这是“两步式接收”的状态中心。

它负责记住：

- 哪个会话已经执行了接收命令
- 这个会话下一条消息应该交给哪个接收 service
- 原来的命令消息 ID 是什么
- 这个等待状态什么时候过期

### `help_service.py`

返回命令总览文本。

### `debug_event_service.py`

返回当前 `AstrMessageEvent` 的关键信息，适合调试和二次开发时快速看字段。

### `demo_assets.py`

负责生成和下载示例资源。

包括：

- 文本文件
- PNG 图片
- WAV 音频
- MP4 视频

这样发送类示例就不需要把大文件直接塞进插件目录。

## 发送类 service

### `send_text_service.py`

最简单的文本发送示例。

### `send_post_service.py`

展示 AstrBot 的普通消息链在飞书侧如何最终变成 `post` 富文本。

### `send_image_service.py`

展示 `Image.fromFileSystem(...)` 的最小用法。

### `send_file_service.py`

展示 `File(...)` 的最小用法。

### `send_audio_service.py`

展示 `Record.fromFileSystem(...)` 的最小用法，并提醒 `ffmpeg` / `Opus` 相关注意点。

### `send_video_service.py`

展示 `Video.fromFileSystem(...)` 的最小用法。

### `send_card_json_service.py`

展示如何用 `lark_card_json(...)` 发送新版 schema 2.0 卡片。

### `send_card_template_service.py`

展示如何用 `lark_card_template(...)` 发送模板卡片。

注意：你必须先填入自己的模板 ID 和变量。

### `send_interactive_content_service.py`

展示如何用 `lark_interactive_content(...)` 透传原始 interactive content。

这更偏底层，适合做模板卡片的兜底或实验性扩展。

## 接收类 service

### `receive_text_service.py`

观察飞书原始 `text` 消息是如何变成 `Plain` 组件的。

### `receive_post_service.py`

观察飞书原始 `post` 消息会被拆成哪些 AstrBot 组件。

### `receive_image_service.py`

观察飞书原始 `image` 消息如何变成 `Image` 组件，并下载为本地文件。

### `receive_file_service.py`

观察飞书原始 `file` 消息如何变成 `File` 组件。

### `receive_audio_service.py`

观察飞书原始 `audio` 消息如何变成 `Record` 组件。

### `receive_video_service.py`

观察飞书原始 `media` 消息如何变成 `Video` 组件。

### `receive_card_callback_service.py`

观察 `card.action.trigger` 回调在 AstrBot 插件层长什么样。

它主要演示三件事：

- `event.get_platform_event_type()` 怎么读
- `event.get_platform_event_payload()` 怎么读
- `event.get_extra("lark_card_callback")` 怎么读

## 推荐复制策略

如果你要从这份 demo 里抄代码，建议按下面方式抄：

- 只发文本：抄 `send_text_service.py`
- 发富文本：抄 `send_post_service.py`
- 发图片/文件/音频/视频：抄对应的 `send_*.py`
- 发新版卡片：抄 `send_card_json_service.py`
- 发模板卡片：抄 `send_card_template_service.py`
- 收卡片点击：抄 `receive_card_callback_service.py`
- 做“两步式接收”：抄 `receive_registry_service.py` + 对应 `receive_*.py`
