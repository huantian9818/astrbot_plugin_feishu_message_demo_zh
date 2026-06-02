"""视频发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import (  # 构造视频消息链。
    Plain,
    Video,
)

from .base_lark_service import BaseLarkService  # 复用平台校验逻辑。
from .demo_assets import DemoAssetBuilder  # 如有需要，下载示例 MP4。


class SendVideoService(BaseLarkService):
    """构造一条通过 Video 组件发送本地 MP4 的消息链。"""

    command_name = "lark_send_video"  # 这个 service 对应的斜杠命令。

    def __init__(self) -> None:
        # 这里保留一个资源构造器实例，避免重复创建。
        self.assets = DemoAssetBuilder()

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 下载或复用本地 MP4 示例文件。
        video_path = await self.assets.ensure_video_file()

        # 返回一段说明加上真正的 Video 组件。
        return [
            Plain(
                "下面这个视频示例会先下载一段公开 MP4 到本地，再通过 `Video` 组件发送。\n"
                "这样做的目的，是让新手能直接看到一个明确的 `media` 发送例子。"
            ),
            Video.fromFileSystem(str(video_path)),
        ]
