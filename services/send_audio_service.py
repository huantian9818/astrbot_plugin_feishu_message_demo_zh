"""音频发送示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import (  # 构造音频消息链。
    Plain,
    Record,
)

from .base_lark_service import BaseLarkService  # 复用平台校验逻辑。
from .demo_assets import DemoAssetBuilder  # 生成本地示例 WAV 文件。


class SendAudioService(BaseLarkService):
    """构造一条把本地 WAV 作为 Record 发送出去的消息链。"""

    command_name = "lark_send_audio"  # 这个 service 对应的斜杠命令。

    def __init__(self) -> None:
        # 这里保留一个资源构造器实例，避免重复创建。
        self.assets = DemoAssetBuilder()

    async def handle(self, event: AstrMessageEvent) -> list:
        # 飞书教学示例只在 Lark 适配器下运行。
        self.ensure_lark(event)

        # 生成或复用本地 WAV 示例文件。
        audio_path = self.assets.ensure_audio_file()

        # 检查 ffmpeg 是否存在，好让说明文字和真实运行环境保持一致。
        ffmpeg_state = "已安装" if self.assets.ffmpeg_available() else "未安装"

        # 返回一段说明加上真正的 Record 组件。
        return [
            Plain(
                "下面这个音频由插件在本地动态生成的 WAV 文件发送。\n"
                f"当前 ffmpeg 状态：{ffmpeg_state}\n"
                "如果你的 AstrBot 运行环境安装了 ffmpeg，Lark 适配层会把它自动转成 Opus；\n"
                "如果没有安装，建议你把这个示例改成自己的 `.opus` 文件。"
            ),
            Record.fromFileSystem(str(audio_path)),
        ]
