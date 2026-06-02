"""音频接收示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from pathlib import Path  # 统一显示下载后的本地路径。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import Record  # 观察解析后的 Record 组件。

from .base_lark_service import BaseReceiveDemoService  # 复用接收示例公共逻辑。


class ReceiveAudioService(BaseReceiveDemoService):
    """观察飞书原始 audio 消息是如何变成 Record 组件的。"""

    command_name = "lark_recv_audio"  # 这个 service 对应的斜杠命令。
    scenario_key = "receive_audio"  # 这个场景在 registry 里使用的键。
    expected_raw_message_type = "audio"  # 期望下一条飞书原始消息类型是 audio。
    expected_label = "单独音频 / 语音消息"  # 类型不匹配时显示给用户看的标签。

    def build_arm_message(self) -> str:
        """告诉用户下一步应该发送什么。"""
        return (
            "已进入音频接收演示模式。\n"
            "下一步：请单独发送一条飞书语音 / 音频消息。\n"
            "插件会展示 AstrBot 如何把它转成 `Record` 组件，并把资源下载成本地文件。"
        )

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """汇总后续音频事件的解析结果。"""
        self.ensure_lark(event)  # 再次确认平台就是飞书。

        records = self.collect_components(event, Record)  # 提取所有 Record 组件。

        lines = self.summarize_common_event(event)  # 先放入共用的摘要字段。
        lines.append(f"audio_count={len(records)}")

        for idx, record in enumerate(records, start=1):
            file_path = Path(
                await record.convert_to_file_path()
            )  # 如有需要，把远程音频下载到本地。
            lines.extend(
                [
                    f"[audio {idx}]",
                    f"path={self.format_path(file_path)}",
                    f"size={self.format_file_size(file_path)}",
                ]
            )

        return "\n".join(lines)
