"""视频接收示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from pathlib import Path  # 统一显示下载后的本地路径。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Video  # 观察解析后的 Video 组件。

from .base_lark_service import BaseReceiveDemoService  # 复用接收示例公共逻辑。


class ReceiveVideoService(BaseReceiveDemoService):
    """观察飞书原始 media 消息是如何变成 Video 组件的。"""

    command_name = "lark_recv_video"  # 这个 service 对应的斜杠命令。
    scenario_key = "receive_video"  # 这个场景在 registry 里使用的键。
    expected_raw_message_type = "media"  # 期望下一条飞书原始消息类型是 media。
    expected_label = "单独视频 / media 消息"  # 类型不匹配时显示给用户看的标签。

    def build_arm_message(self) -> str:
        """告诉用户下一步应该发送什么。"""
        return (
            "已进入视频接收演示模式。\n"
            "下一步：请单独发送一条飞书视频消息。\n"
            "飞书原始类型会是 `media`，AstrBot 会把它映射成 `Video` 组件。"
        )

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """汇总后续视频事件的解析结果。"""
        self.ensure_lark(event)  # 再次确认平台就是飞书。

        videos = self.collect_components(event, Video)  # 提取所有 Video 组件。

        lines = self.summarize_common_event(event)  # 先放入共用的摘要字段。
        lines.append(f"video_count={len(videos)}")

        for idx, video in enumerate(videos, start=1):
            file_path = Path(
                await video.convert_to_file_path()
            )  # 如有需要，把远程视频下载到本地。
            lines.extend(
                [
                    f"[video {idx}]",
                    f"path={self.format_path(file_path)}",
                    f"size={self.format_file_size(file_path)}",
                ]
            )

        return "\n".join(lines)
