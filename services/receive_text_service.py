"""文本接收示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Plain  # 观察解析后的 Plain 组件。

from .base_lark_service import BaseReceiveDemoService  # 复用接收示例公共逻辑。


class ReceiveTextService(BaseReceiveDemoService):
    """观察飞书原始 text 消息是如何变成 Plain 组件的。"""

    command_name = "lark_recv_text"  # 这个 service 对应的斜杠命令。
    scenario_key = "receive_text"  # 这个场景在 registry 里使用的键。
    expected_raw_message_type = "text"  # 期望下一条飞书原始消息类型是 text。
    expected_label = "普通文本消息"  # 类型不匹配时显示给用户看的标签。

    def build_arm_message(self) -> str:
        """告诉用户下一步应该发送什么。"""
        return (
            "已进入文本接收演示模式。\n"
            "下一步：请直接发送一条普通文本消息，不要再发送斜杠命令，也不要带任何附件。\n"
            "插件会检查下一条飞书原始 `text` 消息，是如何被 AstrBot 转成 `Plain` 组件的。"
        )

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """汇总后续文本事件的解析结果。"""
        self.ensure_lark(event)  # 再次确认平台就是飞书。

        plain_components = self.collect_components(
            event, Plain
        )  # 提取所有 Plain 组件。
        plain_texts = [
            comp.text for comp in plain_components
        ]  # 只保留每个组件的文本内容。

        lines = self.summarize_common_event(event)  # 先放入所有接收示例共用的摘要字段。
        lines.extend(
            [
                f"plain_component_count={len(plain_components)}",
                "plain_texts=",
            ]
        )
        lines.extend(f"- {text}" for text in plain_texts)  # 逐条输出每个 Plain 的文本。
        return "\n".join(lines)
