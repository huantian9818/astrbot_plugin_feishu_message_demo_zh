"""富文本 post 接收示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import (  # 观察解析后的富文本组件。
    At,
    Image,
    Plain,
    Video,
)

from .base_lark_service import BaseReceiveDemoService  # 复用接收示例公共逻辑。


class ReceivePostService(BaseReceiveDemoService):
    """观察飞书原始 post 消息是如何变成 AstrBot 组件链的。"""

    command_name = "lark_recv_post"  # 这个 service 对应的斜杠命令。
    scenario_key = "receive_post"  # 这个场景在 registry 里使用的键。
    expected_raw_message_type = "post"  # 期望下一条飞书原始消息类型是 post。
    expected_label = "飞书富文本 / post 消息"  # 类型不匹配时显示给用户看的标签。

    def build_arm_message(self) -> str:
        """告诉用户下一步应该发送什么。"""
        return (
            "已进入富文本 post 接收演示模式。\n"
            "下一步：请发送一条飞书富文本消息，最好带上文本、@、链接或图片。\n"
            "注意：如果你下一条只发普通文本，它会走 `text`，不会命中 `post`。"
        )

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """汇总后续 post 事件的解析结果。"""
        self.ensure_lark(event)  # 再次确认平台就是飞书。

        plain_components = self.collect_components(event, Plain)  # 观察文本组件。
        at_components = self.collect_components(event, At)  # 观察 @ 组件。
        image_components = self.collect_components(event, Image)  # 观察图片组件。
        video_components = self.collect_components(event, Video)  # 观察视频组件。

        lines = self.summarize_common_event(event)  # 先放入共用的摘要字段。
        lines.extend(
            [
                f"plain_component_count={len(plain_components)}",
                f"at_component_count={len(at_components)}",
                f"image_component_count={len(image_components)}",
                f"video_component_count={len(video_components)}",
                "这条消息说明飞书原始 `post` 内容，已经被适配层拆成了 AstrBot 的组件链。",
            ]
        )
        return "\n".join(lines)
