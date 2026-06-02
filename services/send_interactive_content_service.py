"""原始 interactive content 透传发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.all import (  # 使用最底层的飞书 interactive helper。
    lark_interactive_content,
)
from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Plain  # 在卡片前面加一段说明文字。

from .base_lark_service import (  # 复用平台校验逻辑和教学级错误类型。
    BaseLarkService,
    LarkDemoError,
)

TEMPLATE_ID = "replace_with_your_template_id"  # 这里需要替换成真实模板 ID。
TEMPLATE_VERSION_NAME = "1.0.0"  # 这里需要替换成真实已发布版本号。
TEMPLATE_VARIABLE = {  # 这里需要替换成你的模板变量。
    "title": "AstrBot Raw Interactive Demo",
    "content": "Hello from raw interactive content",
}


class SendInteractiveContentService(BaseLarkService):
    """构造一条把原始 interactive content 直接透传给 AstrBot 的消息链。"""

    command_name = "lark_send_interactive_content"  # 这个 service 对应的斜杠命令。

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 如果开发者还没替换占位符，就直接给出明确错误提示。
        if TEMPLATE_ID == "replace_with_your_template_id":
            raise LarkDemoError(
                "请先修改 services/send_interactive_content_service.py 里的模板占位符。"
            )

        # 返回一段说明加上真正的 interactive content helper 组件。
        return [
            Plain("下面这张卡片走的是 `lark_interactive_content(...)` 低层透传示例。"),
            lark_interactive_content(
                {
                    "type": "template",
                    "data": {
                        "template_id": TEMPLATE_ID,
                        "template_version_name": TEMPLATE_VERSION_NAME,
                        "template_variable": TEMPLATE_VARIABLE,
                    },
                }
            ),
        ]
