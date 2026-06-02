"""最小文本发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Plain  # 构造纯文本消息组件。

from .base_lark_service import BaseLarkService  # 复用平台校验逻辑。


class SendTextService(BaseLarkService):
    """构造最简单的一条外发消息链。"""

    command_name = "lark_send_text"  # 这个 service 对应的斜杠命令。

    async def handle(self, event: AstrMessageEvent) -> list[Plain]:
        # 发飞书教学示例前，先确认当前适配器就是 Lark。
        self.ensure_lark(event)

        # 返回一个 Plain 组件，让新手先看到最小可用发送例子。
        return [
            Plain(
                "这是最简单的飞书文本发送示例。\n"
                "插件侧使用的是 `Plain` 组件，Lark 适配层会把它整理成飞书可发送的内容。"
            )
        ]
