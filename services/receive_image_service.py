"""图片接收示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from pathlib import Path  # 统一显示下载后的本地路径。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Image  # 观察解析后的 Image 组件。

from .base_lark_service import BaseReceiveDemoService  # 复用接收示例公共逻辑。


class ReceiveImageService(BaseReceiveDemoService):
    """观察飞书原始 image 消息是如何变成 Image 组件的。"""

    command_name = "lark_recv_image"  # 这个 service 对应的斜杠命令。
    scenario_key = "receive_image"  # 这个场景在 registry 里使用的键。
    expected_raw_message_type = "image"  # 期望下一条飞书原始消息类型是 image。
    expected_label = "单独图片消息"  # 类型不匹配时显示给用户看的标签。

    def build_arm_message(self) -> str:
        """告诉用户下一步应该发送什么。"""
        return (
            "已进入图片接收演示模式。\n"
            "下一步：请单独发送一张图片，不要带文本。\n"
            "如果你发的是“文本 + 图片”的富文本组合，它通常会走 `post`，不是 `image`。"
        )

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """汇总后续图片事件的解析结果。"""
        self.ensure_lark(event)  # 再次确认平台就是飞书。

        images = self.collect_components(event, Image)  # 提取所有 Image 组件。

        lines = self.summarize_common_event(event)  # 先放入共用的摘要字段。
        lines.append(f"image_count={len(images)}")

        for idx, image in enumerate(images, start=1):
            local_path = Path(
                await image.convert_to_file_path()
            )  # 如有需要，把远程资源下载到本地。
            lines.extend(
                [
                    f"[image {idx}]",
                    f"path={self.format_path(local_path)}",
                    f"size={self.format_file_size(local_path)}",
                ]
            )

        return "\n".join(lines)
