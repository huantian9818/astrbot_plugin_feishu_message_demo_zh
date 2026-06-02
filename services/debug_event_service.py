"""用于打印当前 AstrBot 事件摘要的调试 service。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 使用 AstrBot 的事件包装对象。

from .base_lark_service import BaseLarkService  # 复用公共摘要逻辑。


class DebugEventService(BaseLarkService):
    """返回当前事件的一组常用调试字段。"""

    async def handle(self, event: AstrMessageEvent) -> str:
        # 先拿到所有接收示例都会打印的公共字段。
        lines = self.summarize_common_event(event)

        # 再补充一些写新插件时特别常用的字段。
        lines.extend(
            [
                f"platform_id={event.get_platform_id()}",
                f"unified_msg_origin={event.unified_msg_origin}",
                f"sender_id={event.get_sender_id()}",
                f"sender_name={event.get_sender_name()}",
                f"group_id={event.get_group_id()}",
                f"message_type={event.get_message_type()}",
                f"component_count={len(event.get_messages())}",
                f"extra_keys={sorted(event.get_extra().keys())}",
            ]
        )

        # 把所有字段拼成一段纯文本返回。
        return "\n".join(lines)
