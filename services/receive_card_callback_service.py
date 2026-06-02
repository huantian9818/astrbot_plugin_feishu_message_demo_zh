"""卡片回调接收示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。

from .base_lark_service import (  # 复用接收示例公共逻辑和错误类型。
    BaseReceiveDemoService,
    LarkDemoError,
)


class ReceiveCardCallbackService(BaseReceiveDemoService):
    """观察 card.action.trigger 在插件层到底长什么样。"""

    command_name = "lark_recv_card_callback"  # 这个 service 对应的斜杠命令。
    scenario_key = "receive_card_callback"  # 这个场景在 registry 里使用的键。
    expected_platform_event_type = "card.action.trigger"  # 这里期望的是平台事件类型。
    expected_label = "卡片回调事件"  # 类型不匹配时显示给用户看的标签。

    def build_arm_message(self) -> str:
        """告诉用户下一步应该做什么。"""
        return (
            "已进入卡片回调接收演示模式。\n"
            "下一步：请去点击任意一个开启了 request callback 的飞书卡片交互组件。\n"
            "插件会读取 `event.get_platform_event_type()`、"
            "`event.get_platform_event_payload()` 和 "
            '`event.get_extra("lark_card_callback")`。'
        )

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """汇总后续卡片回调事件的解析结果。"""
        self.ensure_lark(event)  # 再次确认平台就是飞书。

        if event.get_platform_event_type() != "card.action.trigger":
            raise LarkDemoError("当前事件不是飞书卡片回调。")

        card_callback = event.get_extra(
            "lark_card_callback", {}
        )  # 读取标准化后的回调数据。
        if not isinstance(card_callback, dict) or not card_callback:
            raise LarkDemoError("没有拿到标准化后的飞书卡片回调数据。")

        action = card_callback.get("action", {})  # 读取标准化后的 action 数据。
        operator = card_callback.get("operator", {})  # 读取触发人的身份信息。
        context = card_callback.get("context", {})  # 读取消息和会话上下文。

        lines = self.summarize_common_event(event)  # 先放入共用的摘要字段。
        lines.extend(
            [
                f"operator_open_id={operator.get('open_id', '')}",
                f"action_tag={action.get('tag', '')}",
                f"action_name={action.get('name', '')}",
                "action_value=",
                self.pretty_json(action.get("value", {})),
                "form_value=",
                self.pretty_json(action.get("form_value", {})),
                f"open_message_id={context.get('open_message_id', '')}",
                f"open_chat_id={context.get('open_chat_id', '')}",
            ]
        )

        return "\n".join(lines)
