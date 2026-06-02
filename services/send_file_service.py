"""文件发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import File, Plain  # 构造文件消息。

from .base_lark_service import BaseLarkService  # 复用平台校验逻辑。
from .demo_assets import DemoAssetBuilder  # 生成本地示例文本文件。


class SendFileService(BaseLarkService):
    """构造一条通过 File 组件发送本地文件的消息链。"""

    command_name = "lark_send_file"  # 这个 service 对应的斜杠命令。

    def __init__(self) -> None:
        # 这里保留一个资源构造器实例，避免重复创建。
        self.assets = DemoAssetBuilder()

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 生成或复用一个本地文本文件。
        file_path = self.assets.ensure_text_file()

        # 返回一段说明加上真正的 File 组件。
        return [
            Plain("下面这个文件演示的是 `File` 组件的发送方式。"),
            File(name=file_path.name, file=str(file_path)),
        ]
