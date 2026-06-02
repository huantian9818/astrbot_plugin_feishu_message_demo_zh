"""富文本 post 发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import (  # 构造混合消息链。
    At,
    Image,
    Plain,
)

from .base_lark_service import BaseLarkService  # 复用平台校验逻辑。
from .demo_assets import DemoAssetBuilder  # 生成本地示例图片。


class SendPostService(BaseLarkService):
    """构造一条最终会在飞书侧变成 post 的消息链。"""

    command_name = "lark_send_post"  # 这个 service 对应的斜杠命令。

    def __init__(self) -> None:
        # 这里保留一个资源构造器实例，避免重复创建。
        self.assets = DemoAssetBuilder()

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 生成或复用一张放在 AstrBot 临时目录里的示例图片。
        image_path = self.assets.ensure_image_file()

        # 读取触发人的身份信息，用来演示 At 组件。
        sender_id = event.get_sender_id()
        sender_name = event.get_sender_name() or sender_id or "当前用户"

        # 先构造最基础的文本部分。
        chain: list = [
            Plain("这是一个富文本 post 发送示例。"),
            Plain("它演示了在一条消息链里同时放文本、@ 和图片。"),
        ]

        # 只有拿到了 sender_id，才真正追加 At 组件。
        if sender_id:
            chain.extend(
                [
                    Plain("当前 @ 的对象是："),
                    At(qq=sender_id, name=sender_name),
                ]
            )

        # 最后追加一张图片和一段说明。
        chain.extend(
            [
                Plain("下面这张图片来自插件自动生成的本地 PNG 文件。"),
                Image.fromFileSystem(str(image_path)),
                Plain(
                    "在 Lark 侧，AstrBot 会把这类普通富文本组件链整理成 `post` 消息发送。"
                ),
            ]
        )

        return chain
