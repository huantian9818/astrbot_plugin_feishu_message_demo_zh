"""图片发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import (  # 构造图片消息链。
    Image,
    Plain,
)

from .base_lark_service import BaseLarkService  # 复用平台校验逻辑。
from .demo_assets import DemoAssetBuilder  # 生成本地示例图片。


class SendImageService(BaseLarkService):
    """构造一条发送本地 PNG 图片的消息链。"""

    command_name = "lark_send_image"  # 这个 service 对应的斜杠命令。

    def __init__(self) -> None:
        # 这里保留一个资源构造器实例，避免重复创建。
        self.assets = DemoAssetBuilder()

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 生成或复用一张示例 PNG。
        image_path = self.assets.ensure_image_file()

        # 返回一段说明加上一张真正的图片组件。
        return [
            Plain("下面这张图片来自插件在本地动态生成的 PNG 文件。"),
            Image.fromFileSystem(str(image_path)),
        ]
