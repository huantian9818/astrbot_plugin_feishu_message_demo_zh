"""文件接收示例。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from pathlib import Path  # 统一显示下载后的本地路径。

from astrbot.api.event import AstrMessageEvent  # 读取当前 AstrBot 事件。
from astrbot.api.message_components import File  # 观察解析后的 File 组件。

from .base_lark_service import BaseReceiveDemoService  # 复用接收示例公共逻辑。


class ReceiveFileService(BaseReceiveDemoService):
    """观察飞书原始 file 消息是如何变成 File 组件的。"""

    command_name = "lark_recv_file"  # 这个 service 对应的斜杠命令。
    scenario_key = "receive_file"  # 这个场景在 registry 里使用的键。
    expected_raw_message_type = "file"  # 期望下一条飞书原始消息类型是 file。
    expected_label = "单独文件消息"  # 类型不匹配时显示给用户看的标签。

    def build_arm_message(self) -> str:
        """告诉用户下一步应该发送什么。"""
        return (
            "已进入文件接收演示模式。\n"
            "下一步：请单独发送一个文件消息。\n"
            "插件会展示适配层把飞书文件下载到本地后，如何映射成 AstrBot `File` 组件。"
        )

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """汇总后续文件事件的解析结果。"""
        self.ensure_lark(event)  # 再次确认平台就是飞书。

        files = self.collect_components(event, File)  # 提取所有 File 组件。

        lines = self.summarize_common_event(event)  # 先放入共用的摘要字段。
        lines.append(f"file_count={len(files)}")

        for idx, file_comp in enumerate(files, start=1):
            file_path = Path(
                await file_comp.get_file()
            )  # 如有需要，把远程文件下载到本地。
            lines.extend(
                [
                    f"[file {idx}]",
                    f"name={file_comp.name}",
                    f"path={self.format_path(file_path)}",
                    f"size={self.format_file_size(file_path)}",
                ]
            )

        return "\n".join(lines)
