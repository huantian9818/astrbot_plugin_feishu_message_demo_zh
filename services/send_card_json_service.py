"""新版 schema 2.0 卡片 JSON 发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.all import lark_card_json  # 使用公开的飞书卡片 helper。
from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Plain  # 在卡片前面加一段说明文字。

from .base_lark_service import BaseLarkService  # 复用平台校验逻辑。


class SendCardJsonService(BaseLarkService):
    """构造一条发送飞书 schema 2.0 卡片的消息链。"""

    command_name = "lark_send_card_json"  # 这个 service 对应的斜杠命令。

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 读取触发人的身份信息，让示例卡片显示实时上下文。
        sender = event.get_sender_name() or event.get_sender_id() or "unknown"

        # 返回一段说明加上真正的卡片 helper 组件。
        return [
            Plain("下面这张卡片由 `lark_card_json(...)` 直接构造并发送。"),
            lark_card_json(
                {
                    "schema": "2.0",
                    "header": {
                        "title": {
                            "tag": "plain_text",
                            "content": "AstrBot Lark Card JSON Demo",
                        }
                    },
                    "body": {
                        "elements": [
                            {
                                "tag": "markdown",
                                "content": "**这是新版 schema 2.0 卡片发送示例**",
                            },
                            {
                                "tag": "markdown",
                                "content": (
                                    "插件不需要自己去调飞书 SDK，只需要生成 `Json` 组件即可。\n"
                                    f"当前会话：`{event.session_id}`"
                                ),
                            },
                            {
                                "tag": "markdown",
                                "content": f"触发用户：`{sender}`",
                            },
                        ]
                    },
                }
            ),
        ]
