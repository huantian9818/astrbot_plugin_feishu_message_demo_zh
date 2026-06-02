# AstrBot 飞书消息 Demo（中文版）

一个面向新手和 AI 协作开发的 AstrBot 飞书 / Lark 教学插件。

它把常见飞书消息能力拆成了多个独立、短小、可直接复制的 service 文件，覆盖：

- 文本、富文本 `post`、图片、文件、音频、视频的发送
- 文本、`post`、图片、文件、音频、视频的接收解析
- 新版 schema 2.0 卡片发送
- 模板卡片发送
- 原始 interactive content 透传
- `card.action.trigger` 卡片回调解析

如果你要做的是“看懂 AstrBot 飞书插件怎么写”“抄一个最小可用示例开始改业务”“让 AI 在现成结构上继续扩展”，这份仓库就是为这个场景准备的。

## 适用场景

- 第一次写 AstrBot 飞书插件
- 想对照最小示例学习不同消息类型的发收方式
- 想快速确认 AstrBot 在插件层把飞书消息解析成了哪些组件
- 想给 AI 一个结构清楚、职责明确、方便局部修改的代码底座

## 特性概览

| 类别 | 覆盖内容 |
| --- | --- |
| 发送示例 | `Plain`、`post`、`Image`、`File`、`Record`、`Video`、`lark_card_json(...)`、`lark_card_template(...)`、`lark_interactive_content(...)` |
| 接收示例 | `text`、`post`、`image`、`file`、`audio`、`media`、`card.action.trigger` |
| 教学结构 | 一个消息类型一个 service 文件 |
| 调试能力 | 输出当前 `AstrMessageEvent` 常用字段和组件顺序 |
| 资源策略 | 图片 / 文件 / 音频本地生成，视频首次运行时自动下载 |

## 运行前提

| 项目 | 要求 |
| --- | --- |
| AstrBot 版本 | `>=4.5.7,<5` |
| 平台适配器 | `lark` |
| Python 依赖 | 使用 AstrBot 运行环境即可，本插件没有额外第三方依赖 |
| 网络 | `lark_send_video` 首次运行时需要联网下载示例 MP4 |
| 可选工具 | 安装 `ffmpeg` 后，音频发送链路更接近真实飞书语音场景 |

`metadata.yaml` 当前声明如下：

- 插件名：`astrbot_plugin_feishu_message_demo_zh`
- 显示名：`AstrBot 飞书消息 Demo（中文版）`
- 支持平台：`lark`

## 快速开始

### 1. 准备 AstrBot 飞书环境

先确保你的 AstrBot 已经完成飞书 / Lark 适配器接入，并且机器人能正常收发消息。

这份仓库本身不负责：

- 飞书应用创建
- 事件订阅开通
- 机器人权限配置
- AstrBot 主程序安装

它只负责提供“插件层怎么写”的完整样例。

### 2. 安装插件

把这个目录放进你的 AstrBot 插件目录，然后重启 AstrBot。

目录名建议保持为：

```text
astrbot_plugin_feishu_message_demo_zh
```

如果你是从源码仓库直接拉取，仓库地址是：

```text
git@github.com:huantian9818/astrbot_plugin_feishu_message_demo_zh.git
```

### 3. 先跑帮助命令

```text
/lark_demo_help
```

它会列出当前插件暴露的全部演示命令。

### 4. 推荐体验顺序

建议按这个顺序跑，理解会最快：

1. `/lark_demo_help`
2. `/lark_send_text`
3. `/lark_recv_text`
4. `/lark_send_post`
5. `/lark_recv_post`
6. `/lark_send_image`
7. `/lark_send_card_json`
8. `/lark_recv_card_callback`

## 命令总览

### 发送示例

| 命令 | 说明 |
| --- | --- |
| `/lark_send_text` | 发送最简单的一条文本消息 |
| `/lark_send_post` | 发送一条包含文本、`@` 和图片的富文本消息链，飞书侧会整理为 `post` |
| `/lark_send_image` | 发送插件在本地自动生成的 PNG |
| `/lark_send_file` | 发送插件在本地自动生成的文本文件 |
| `/lark_send_audio` | 发送插件在本地自动生成的 WAV 音频 |
| `/lark_send_video` | 下载并发送一段公开 MP4 |
| `/lark_send_media` | `/lark_send_video` 的别名 |
| `/lark_send_card_json` | 发送新版 schema 2.0 JSON 卡片 |
| `/lark_send_card_template` | 发送模板卡片 helper 示例 |
| `/lark_send_interactive_content` | 发送原始 interactive content 透传示例 |

### 接收示例

| 命令 | 说明 |
| --- | --- |
| `/lark_recv_text` | 等待下一条飞书 `text` 消息，并展示它如何被解析成 `Plain` |
| `/lark_recv_post` | 等待下一条飞书 `post` 消息，并展示组件链拆分结果 |
| `/lark_recv_image` | 等待下一条飞书 `image` 消息，并下载资源到本地 |
| `/lark_recv_file` | 等待下一条飞书 `file` 消息，并展示本地文件路径和大小 |
| `/lark_recv_audio` | 等待下一条飞书 `audio` 消息，并展示本地音频路径和大小 |
| `/lark_recv_video` | 等待下一条飞书 `media` 消息，并展示本地视频路径和大小 |
| `/lark_recv_media` | `/lark_recv_video` 的别名 |
| `/lark_recv_card_callback` | 等待下一次 `card.action.trigger` 回调，并解析标准化回调数据 |

### 调试命令

| 命令 | 说明 |
| --- | --- |
| `/lark_demo_help` | 输出全部命令说明 |
| `/lark_debug_event` | 输出当前事件的常用字段、组件顺序和 `extra` 键 |

## 两步式接收是什么

这份插件的接收示例大多不是“一条命令立刻完成”，而是“两步式”：

1. 先执行 `/lark_recv_xxx`
2. 插件把“当前会话下一条指定类型消息”登记到 `ReceiveRegistryService`
3. 你再发送真正的飞书消息
4. 插件把这条消息交给对应的 `receive_*.py` 处理并输出解析结果

这样设计的原因是：

- 飞书图片、文件、语音、视频通常不是斜杠命令文本
- 命令本身和被观察的原始消息类型是两回事
- 这种写法更接近真实业务里的“等待下一条消息”交互

`ReceiveRegistryService` 还做了两件事：

- 以 `session_id` 为粒度隔离不同会话的等待状态
- 给等待状态设置 10 分钟 TTL，避免旧状态一直残留

## 关键限制与注意事项

### 1. 模板卡片默认不能直接用

下面两个文件内置的是占位符：

- `services/send_card_template_service.py`
- `services/send_interactive_content_service.py`

在运行以下命令前，你需要改成自己的真实值：

- `TEMPLATE_ID`
- `TEMPLATE_VERSION_NAME`
- `TEMPLATE_VARIABLE`

否则插件会直接抛出教学级错误提示，不会真正发送卡片。

### 2. 音频发送默认是本地 WAV

`/lark_send_audio` 会生成一个本地 `sample_audio.wav`。

如果 AstrBot 运行环境里安装了 `ffmpeg`，Lark 适配层会更方便地把它转成目标格式；如果没有装，建议把示例换成你自己的 `.opus` 文件，以便更贴近正式业务。

### 3. 视频发送首次需要联网

`/lark_send_video` 会在首次运行时下载一个公开 MP4 到 AstrBot 临时目录：

- 来源：MDN 示例视频
- 代码位置：`services/demo_assets.py`

如果下载失败，插件会提示你检查网络，或者把 `SAMPLE_VIDEO_URL` 换成自己的视频地址。

### 4. 富文本 `post` 和普通 `text` 不是一回事

`/lark_recv_post` 期待的是飞书原始 `message_type=post`。

如果你只是发了一条普通文本，它会走 `text`，不会命中 `post` 接收示例。

同理：

- “单独一张图片”通常是 `image`
- “文本 + 图片组合消息”更可能被飞书当成 `post`

### 5. 卡片回调必须真的产生 `card.action.trigger`

`/lark_recv_card_callback` 不是让你再发一条文本，而是让你去点击一张开启了 callback 的飞书卡片交互组件。

真正会被演示逻辑接收的是：

```text
platform_event_type = card.action.trigger
```

## 代码结构分析

这份代码的结构非常适合教学和 AI 协作，核心设计有 4 层。

### 1. `main.py` 只做调度

入口类 `Main` 负责：

- 实例化全部 service
- 注册命令
- 统一处理发送类异常
- 启动和消费“两步式接收”状态
- 单独监听 `card.action.trigger`

也就是说，业务细节没有堆在入口文件里，而是分散到了小 service 中。

### 2. `BaseLarkService` 提供公共能力

`services/base_lark_service.py` 里集中放了高频复用逻辑，例如：

- `ensure_lark(...)`：平台校验
- `collect_components(...)`：按组件类型抽取消息内容
- `summarize_common_event(...)`：生成统一调试摘要
- `format_path(...)` / `format_file_size(...)`：输出本地文件信息

接收示例的公共接口也定义在这里，所以新增一个 `receive_xxx_service.py` 会很顺手。

### 3. `ReceiveRegistryService` 管下一条消息

这个 service 是两步式接收的关键。

它保存：

- 当前会话正在等待哪个场景
- 是由哪个命令触发的
- 原始命令消息的 `message_id`
- 这个等待状态是什么时候创建的

这样 `main.py` 就能只专注于分发，不必在入口里手写一堆状态判断。

### 4. 一个消息类型一个文件

发送和接收都保持了“一个类型一个 service”的组织方式：

- 新手容易找
- AI 容易局部理解
- 复制示例时不容易把无关逻辑一起带走
- 改动范围清楚，适合持续扩展

## 示例资源是怎么准备的

`services/demo_assets.py` 统一负责示例资源生成与下载：

- `ensure_text_file()`：创建示例文本文件
- `ensure_image_file()`：解码内嵌 PNG
- `ensure_audio_file()`：生成 16 kHz 单声道 WAV
- `ensure_video_file()`：异步下载公开 MP4

这些资源都会放到 AstrBot 临时目录下的：

```text
astrbot_lark_message_demo
```

这样仓库本身保持干净，不需要提交大体积二进制文件。

## 目录结构

```text
astrbot_plugin_feishu_message_demo_zh/
├── metadata.yaml
├── main.py
├── README.md
├── __init__.py
├── docs/
│   ├── quick-start-zh.md
│   ├── ai-guide-zh.md
│   └── source-walkthrough-zh.md
└── services/
    ├── __init__.py
    ├── base_lark_service.py
    ├── debug_event_service.py
    ├── demo_assets.py
    ├── help_service.py
    ├── receive_audio_service.py
    ├── receive_card_callback_service.py
    ├── receive_file_service.py
    ├── receive_image_service.py
    ├── receive_post_service.py
    ├── receive_registry_service.py
    ├── receive_text_service.py
    ├── receive_video_service.py
    ├── send_audio_service.py
    ├── send_card_json_service.py
    ├── send_card_template_service.py
    ├── send_file_service.py
    ├── send_image_service.py
    ├── send_interactive_content_service.py
    ├── send_post_service.py
    ├── send_text_service.py
    └── send_video_service.py
```

## 建议阅读顺序

如果你想最快看懂这套代码，建议按下面顺序读：

1. `README.md`
2. `docs/quick-start-zh.md`
3. `main.py`
4. `services/base_lark_service.py`
5. `services/receive_registry_service.py`
6. 你当前关心的 `send_*.py` 或 `receive_*.py`

如果你准备把这份仓库交给 AI 继续开发，再补读：

1. `docs/ai-guide-zh.md`
2. `docs/source-walkthrough-zh.md`

## 如何基于它继续扩展

### 新增一种发送类型

推荐做法：

1. 参考最接近的 `services/send_*.py`
2. 新建 `services/send_xxx_service.py`
3. 在 `services/__init__.py` 导出
4. 在 `main.py` 中实例化并注册命令
5. 继续复用 `_send_chain_or_error(...)`

### 新增一种接收类型

推荐做法：

1. 新建 `services/receive_xxx_service.py`
2. 设置 `command_name`
3. 设置 `scenario_key`
4. 设置 `expected_raw_message_type` 或 `expected_platform_event_type`
5. 实现 `build_arm_message()`
6. 实现 `handle_received_event()`
7. 在 `services/__init__.py` 导出
8. 在 `main.py` 里完成注册和分发

## 常见问题

### 为什么 `/lark_recv_image` 后发“图文消息”没反应

因为图文组合通常会被飞书归类成 `post`，而不是纯 `image`。

### 为什么 `/lark_recv_card_callback` 后发普通消息没反应

因为它等的是平台事件 `card.action.trigger`，不是普通消息。

### 为什么卡片模板发送报错

因为仓库默认保留了模板占位符，避免把作者自己的模板 ID 写死在公开示例里。

### 为什么这个仓库故意拆成很多小文件

因为它的目标是教学和扩展，不是压缩代码体积。

## 相关文档

- [快速开始](docs/quick-start-zh.md)
- [AI 协作说明](docs/ai-guide-zh.md)
- [逐文件中文导读](docs/source-walkthrough-zh.md)

## 仓库信息

- GitHub：<https://github.com/huantian9818/astrbot_plugin_feishu_message_demo_zh>
- Clone：`git@github.com:huantian9818/astrbot_plugin_feishu_message_demo_zh.git`
