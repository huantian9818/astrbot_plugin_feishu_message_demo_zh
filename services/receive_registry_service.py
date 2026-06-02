"""管理“两步式接收示例”的等待状态。

接收示例的运行方式分成两步：
1. 用户先执行一个命令，例如 `/lark_recv_image`
2. 用户再发送一条真正需要被观察的飞书消息

这个注册表会按 session 记录这份临时等待状态。
"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

import time  # 用来计算等待状态的过期时间。
from dataclasses import dataclass  # 让注册表项更轻量、可读。

from astrbot.api.event import AstrMessageEvent  # 读取 session 和消息信息。

from .base_lark_service import BaseLarkService  # 复用 message_id 读取逻辑。


@dataclass(slots=True)
class ReceiveExpectation:
    """描述某个会话当前正在等待哪一种后续事件。"""

    scenario_key: str  # 标识应该分发到哪个接收 service。
    command_name: str  # 记住是哪个命令启动了这个等待状态。
    armed_message_id: str  # 记住原始命令消息的 message_id。
    created_at: float  # 记住等待状态创建的时间。


class ReceiveRegistryService:
    """按 session 保存一条接收等待状态。"""

    TTL_SECONDS = 600  # 十分钟后自动清理过期等待状态。

    def __init__(self) -> None:
        # 用 session_id 做键，保证每个会话维护自己的接收状态。
        self._expectations: dict[str, ReceiveExpectation] = {}

    def arm(
        self,
        event: AstrMessageEvent,
        *,
        scenario_key: str,
        command_name: str,
    ) -> ReceiveExpectation:
        """为当前会话登记一条新的等待状态。"""
        expectation = ReceiveExpectation(
            scenario_key=scenario_key,
            command_name=command_name,
            armed_message_id=BaseLarkService.get_message_id(event),
            created_at=time.time(),
        )

        # 同一个会话如果已经有旧状态，就直接覆盖成新的。
        self._expectations[event.session_id] = expectation
        return expectation

    def peek(self, event: AstrMessageEvent) -> ReceiveExpectation | None:
        """读取当前会话的有效等待状态。"""
        self._cleanup()  # 每次读取前都顺手清理过期状态。
        return self._expectations.get(event.session_id)

    def clear(self, session_id: str) -> None:
        """清除某个会话的等待状态。"""
        self._expectations.pop(session_id, None)

    @staticmethod
    def is_arming_message(
        event: AstrMessageEvent,
        expectation: ReceiveExpectation,
    ) -> bool:
        """判断当前消息是不是“启动接收示例”的那条原始命令消息。"""
        return BaseLarkService.get_message_id(event) == expectation.armed_message_id

    def _cleanup(self) -> None:
        """删除所有已经超过 TTL 的等待状态。"""
        now = time.time()  # 统一读取一次当前时间，保持比较逻辑一致。
        expired = [
            session_id
            for session_id, expectation in self._expectations.items()
            if now - expectation.created_at > self.TTL_SECONDS
        ]

        for session_id in expired:
            self._expectations.pop(session_id, None)
