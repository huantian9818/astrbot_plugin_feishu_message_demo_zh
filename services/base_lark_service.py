"""飞书 / Lark 教学插件的公共基类与工具方法。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

import json  # 把调试数据格式化成更易读的 JSON。
from pathlib import Path  # 统一处理本地文件路径。
from typing import TypeVar  # 给 collect_components() 保留准确类型信息。

from astrbot.api.event import AstrMessageEvent  # 使用 AstrBot 的事件包装对象。

T = TypeVar("T")  # 表示 collect_components() 期望提取的组件类型。


class LarkDemoError(Exception):
    """当 demo 被错误使用时抛出的教学级异常。"""


class BaseLarkService:
    """为所有发送和接收示例提供公共能力。"""

    command_name = ""  # 具体 service 对应的斜杠命令名。
    scenario_key = ""  # 两步式接收示例在 registry 里使用的场景键。

    def ensure_lark(self, event: AstrMessageEvent) -> None:
        """拒绝非飞书平台事件，因为这套示例是飞书适配器专用的。"""
        if event.get_platform_name() != "lark":
            raise LarkDemoError("这个示例插件只支持飞书 / Lark 适配器。")

    def collect_components(
        self,
        event: AstrMessageEvent,
        component_type: type[T],
    ) -> list[T]:
        """从消息链里提取指定类型的所有组件。"""
        return [
            comp for comp in event.get_messages() if isinstance(comp, component_type)
        ]

    @staticmethod
    def pretty_json(data: object) -> str:
        """把字典或列表渲染成带缩进、适合调试阅读的 JSON。"""
        return json.dumps(data, ensure_ascii=False, indent=2)

    @staticmethod
    def format_path(path: str | Path) -> str:
        """把路径转成绝对路径字符串，便于开发者直接定位文件。"""
        return str(Path(path).resolve())

    @staticmethod
    def format_file_size(path: str | Path) -> str:
        """把本地文件大小转换成人更容易阅读的格式。"""
        file_path = Path(path)  # 先统一转成 Path 对象。
        if not file_path.exists():
            return "0 B"  # 如果文件不存在，就返回一个稳定值。

        size = file_path.stat().st_size  # 读取字节大小。
        units = ["B", "KB", "MB", "GB"]  # 用于显示的单位列表。
        idx = 0  # 当前单位所在下标。
        value = float(size)  # 转成浮点数，后面连续除法更自然。

        while value >= 1024 and idx < len(units) - 1:
            value /= 1024  # 进入下一档单位。
            idx += 1  # 同步推进单位标签。

        return f"{value:.2f} {units[idx]}"  # 返回最终格式化结果。

    @staticmethod
    def describe_component_order(event: AstrMessageEvent) -> str:
        """按顺序列出 AstrBot 解析出的组件类型，方便观察消息链结构。"""
        parts: list[str] = []  # 每个组件对应一行描述。
        for idx, comp in enumerate(event.get_messages(), start=1):
            parts.append(f"{idx}. {comp.__class__.__name__}")
        return "\n".join(parts) if parts else "<empty>"

    @staticmethod
    def get_raw_message_type(event: AstrMessageEvent) -> str:
        """从平台原始 payload 里读取飞书消息原始类型。"""
        payload = event.get_platform_event_payload()  # 拿到适配器保留的原始载荷。

        if isinstance(payload, dict):
            # webhook 模式下通常是字典，所以直接从常见键里读取。
            return str(payload.get("message_type", "") or payload.get("msg_type", ""))

        # socket 模式下通常是对象，所以尝试读取属性。
        message_type = getattr(payload, "message_type", "")
        if message_type:
            return str(message_type)

        return ""  # 如果读不到，就返回空字符串。

    @staticmethod
    def get_message_id(event: AstrMessageEvent) -> str:
        """从 AstrBot 包装后的 message_obj 上读取当前消息 ID。"""
        return str(getattr(event.message_obj, "message_id", "") or "")

    def summarize_common_event(self, event: AstrMessageEvent) -> list[str]:
        """生成所有接收示例都会复用的一组公共调试字段。"""
        return [
            f"platform={event.get_platform_name()}",
            f"platform_event_type={event.get_platform_event_type()}",
            f"raw_message_type={self.get_raw_message_type(event)}",
            f"session_id={event.session_id}",
            f"message_id={self.get_message_id(event)}",
            f"message_str={event.message_str}",
            f"message_outline={event.get_message_outline()}",
            "component_order=",
            self.describe_component_order(event),
        ]


class BaseReceiveDemoService(BaseLarkService):
    """定义所有“两步式接收示例”共同遵守的接口。"""

    expected_raw_message_type = ""  # 普通消息场景期望的飞书原始消息类型。
    expected_platform_event_type = ""  # 回调场景期望的平台事件类型。
    expected_label = ""  # 给错误提示使用的人类可读标签。

    def build_arm_message(self) -> str:
        """返回启动接收示例后，应该提示用户发送什么的说明文本。"""
        raise NotImplementedError

    async def handle_received_event(self, event: AstrMessageEvent) -> str:
        """读取后续事件并返回一段便于教学和调试的说明文本。"""
        raise NotImplementedError

    def matches(self, event: AstrMessageEvent) -> bool:
        """判断当前后续事件是否符合这个接收示例的预期。"""
        if (
            self.expected_platform_event_type
            and event.get_platform_event_type() != self.expected_platform_event_type
        ):
            return False  # 如果是回调场景且事件类型不匹配，直接拒绝。

        if self.expected_raw_message_type:
            return self.get_raw_message_type(event) == self.expected_raw_message_type

        return True  # 如果没有额外规则，就默认接受。

    def build_mismatch_message(self, event: AstrMessageEvent) -> str:
        """构造一段清楚说明“为什么类型不匹配”的错误文本。"""
        actual_platform_event_type = event.get_platform_event_type() or "<empty>"
        actual_raw_message_type = self.get_raw_message_type(event) or "<empty>"
        command = f"/{self.command_name}" if self.command_name else "对应命令"

        if self.expected_platform_event_type:
            expected = f"平台事件 `{self.expected_platform_event_type}`"
            actual = f"平台事件 `{actual_platform_event_type}`"
        else:
            expected = f"Lark 原始消息类型 `{self.expected_raw_message_type}`"
            actual = f"Lark 原始消息类型 `{actual_raw_message_type}`"

        return (
            f"这次收到的不是预期的 {self.expected_label}。\n"
            f"期望的是: {expected}\n"
            f"实际收到的是: {actual}\n"
            f"请重新执行 `{command}`，然后按提示发送正确类型的下一条消息。"
        )
