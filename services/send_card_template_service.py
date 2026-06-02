"""模板卡片发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.all import lark_card_template  # 使用公开的模板卡片 helper。
from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Plain  # 在卡片前面加一段说明文字。

from .base_lark_service import (  # 复用平台校验逻辑和教学级错误类型。
    BaseLarkService,
    LarkDemoError,
)

TEMPLATE_ID = "replace_with_your_template_id"  # 这里需要替换成真实模板 ID。
TEMPLATE_VERSION_NAME = "1.0.0"  # 这里需要替换成真实已发布版本号。
TEMPLATE_VARIABLE = {  # 这里需要替换成你的模板变量。
    "title": "AstrBot Template Card Demo",
    "content": "Hello from AstrBot",
}


class SendCardTemplateService(BaseLarkService):
    """构造一条发送飞书已发布模板卡片的消息链。"""

    command_name = "lark_send_card_template"  # 这个 service 对应的斜杠命令。

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 如果开发者还没替换占位符，就直接给出明确错误提示。
        if TEMPLATE_ID == "replace_with_your_template_id":
            raise LarkDemoError(
                "请先修改 services/send_card_template_service.py 里的 TEMPLATE_ID、"
                "TEMPLATE_VERSION_NAME 和 TEMPLATE_VARIABLE，然后再执行 /lark_send_card_template。"
            )

        # 返回一段说明加上真正的模板卡片 helper 组件。
        return [
            Plain("下面这张卡片由 `lark_card_template(...)` 发送。"),
            lark_card_template(
                TEMPLATE_ID,
                template_version_name=TEMPLATE_VERSION_NAME,
                template_variable=TEMPLATE_VARIABLE,
            ),
        ]
