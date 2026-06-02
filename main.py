"""飞书 / Lark 消息教学插件入口。

这份中文说明版保留了原有的教学结构，方便新手和 AI 先通过中文文档掌握整体思路，
再回到各个 service 文件里看具体实现。
"""

from __future__ import annotations  # Keep type hints modern and lightweight.

from astrbot.api import logger, star  # Import logging and the plugin base types.
from astrbot.api.event import (  # Import the event object and decorator helpers.
    AstrMessageEvent,
    filter,
)

try:
    # Prefer relative imports when the plugin is loaded as a normal package.
    from .services import (
        BaseReceiveDemoService,
        DebugEventService,
        HelpService,
        LarkDemoError,
        ReceiveAudioService,
        ReceiveCardCallbackService,
        ReceiveExpectation,
        ReceiveFileService,
        ReceiveImageService,
        ReceivePostService,
        ReceiveRegistryService,
        ReceiveTextService,
        ReceiveVideoService,
        SendAudioService,
        SendCardJsonService,
        SendCardTemplateService,
        SendFileService,
        SendImageService,
        SendInteractiveContentService,
        SendPostService,
        SendTextService,
        SendVideoService,
    )
except ImportError:
    # Fall back to local imports in looser development setups.
    from services import (
        BaseReceiveDemoService,
        DebugEventService,
        HelpService,
        LarkDemoError,
        ReceiveAudioService,
        ReceiveCardCallbackService,
        ReceiveExpectation,
        ReceiveFileService,
        ReceiveImageService,
        ReceivePostService,
        ReceiveRegistryService,
        ReceiveTextService,
        ReceiveVideoService,
        SendAudioService,
        SendCardJsonService,
        SendCardTemplateService,
        SendFileService,
        SendImageService,
        SendInteractiveContentService,
        SendPostService,
        SendTextService,
        SendVideoService,
    )


class Main(star.Star):
    """Register all demo commands and route incoming Lark events."""

    def __init__(self, context: star.Context) -> None:
        self.context = context
        self.help_service = HelpService()
        self.debug_event_service = DebugEventService()
        self.receive_registry = ReceiveRegistryService()

        self.send_text_service = SendTextService()
        self.send_post_service = SendPostService()
        self.send_image_service = SendImageService()
        self.send_file_service = SendFileService()
        self.send_audio_service = SendAudioService()
        self.send_video_service = SendVideoService()
        self.send_card_json_service = SendCardJsonService()
        self.send_card_template_service = SendCardTemplateService()
        self.send_interactive_content_service = SendInteractiveContentService()

        self.receive_text_service = ReceiveTextService()
        self.receive_post_service = ReceivePostService()
        self.receive_image_service = ReceiveImageService()
        self.receive_file_service = ReceiveFileService()
        self.receive_audio_service = ReceiveAudioService()
        self.receive_video_service = ReceiveVideoService()
        self.receive_card_callback_service = ReceiveCardCallbackService()

        self.receive_services: dict[str, BaseReceiveDemoService] = {
            self.receive_text_service.scenario_key: self.receive_text_service,
            self.receive_post_service.scenario_key: self.receive_post_service,
            self.receive_image_service.scenario_key: self.receive_image_service,
            self.receive_file_service.scenario_key: self.receive_file_service,
            self.receive_audio_service.scenario_key: self.receive_audio_service,
            self.receive_video_service.scenario_key: self.receive_video_service,
            self.receive_card_callback_service.scenario_key: (
                self.receive_card_callback_service
            ),
        }

    async def initialize(self) -> None:
        logger.info("astrbot_plugin_feishu_message_demo_zh loaded")

    async def _send_chain_or_error(self, event: AstrMessageEvent, service):
        try:
            chain = await service.handle(event)
        except LarkDemoError as exc:
            yield event.plain_result(str(exc))
            return

        event.stop_event()
        yield event.chain_result(chain)

    async def _reply_text_or_error(self, event: AstrMessageEvent, service):
        try:
            result = await service.handle(event)
        except LarkDemoError as exc:
            yield event.plain_result(str(exc))
            return

        event.stop_event()
        yield event.plain_result(result)

    async def _arm_receive_demo(
        self,
        event: AstrMessageEvent,
        service: BaseReceiveDemoService,
    ):
        try:
            service.ensure_lark(event)
            self.receive_registry.arm(
                event,
                scenario_key=service.scenario_key,
                command_name=service.command_name,
            )
            result = service.build_arm_message()
        except LarkDemoError as exc:
            yield event.plain_result(str(exc))
            return

        event.stop_event()
        yield event.plain_result(result)

    def _get_receive_service(
        self,
        expectation: ReceiveExpectation,
    ) -> BaseReceiveDemoService | None:
        return self.receive_services.get(expectation.scenario_key)

    @filter.command("lark_demo_help")
    async def lark_demo_help(self, event: AstrMessageEvent):
        async for result in self._reply_text_or_error(event, self.help_service):
            yield result

    @filter.command("lark_debug_event")
    async def lark_debug_event(self, event: AstrMessageEvent):
        async for result in self._reply_text_or_error(event, self.debug_event_service):
            yield result

    @filter.command("lark_send_text")
    async def lark_send_text(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(event, self.send_text_service):
            yield result

    @filter.command("lark_send_post")
    async def lark_send_post(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(event, self.send_post_service):
            yield result

    @filter.command("lark_send_image")
    async def lark_send_image(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(event, self.send_image_service):
            yield result

    @filter.command("lark_send_file")
    async def lark_send_file(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(event, self.send_file_service):
            yield result

    @filter.command("lark_send_audio")
    async def lark_send_audio(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(event, self.send_audio_service):
            yield result

    @filter.command("lark_send_video", alias={"lark_send_media"})
    async def lark_send_video(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(event, self.send_video_service):
            yield result

    @filter.command("lark_send_card_json")
    async def lark_send_card_json(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(
            event,
            self.send_card_json_service,
        ):
            yield result

    @filter.command("lark_send_card_template")
    async def lark_send_card_template(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(
            event,
            self.send_card_template_service,
        ):
            yield result

    @filter.command("lark_send_interactive_content")
    async def lark_send_interactive_content(self, event: AstrMessageEvent):
        async for result in self._send_chain_or_error(
            event,
            self.send_interactive_content_service,
        ):
            yield result

    @filter.command("lark_recv_text")
    async def lark_recv_text(self, event: AstrMessageEvent):
        async for result in self._arm_receive_demo(event, self.receive_text_service):
            yield result

    @filter.command("lark_recv_post")
    async def lark_recv_post(self, event: AstrMessageEvent):
        async for result in self._arm_receive_demo(event, self.receive_post_service):
            yield result

    @filter.command("lark_recv_image")
    async def lark_recv_image(self, event: AstrMessageEvent):
        async for result in self._arm_receive_demo(event, self.receive_image_service):
            yield result

    @filter.command("lark_recv_file")
    async def lark_recv_file(self, event: AstrMessageEvent):
        async for result in self._arm_receive_demo(event, self.receive_file_service):
            yield result

    @filter.command("lark_recv_audio")
    async def lark_recv_audio(self, event: AstrMessageEvent):
        async for result in self._arm_receive_demo(event, self.receive_audio_service):
            yield result

    @filter.command("lark_recv_video", alias={"lark_recv_media"})
    async def lark_recv_video(self, event: AstrMessageEvent):
        async for result in self._arm_receive_demo(event, self.receive_video_service):
            yield result

    @filter.command("lark_recv_card_callback")
    async def lark_recv_card_callback(self, event: AstrMessageEvent):
        async for result in self._arm_receive_demo(
            event,
            self.receive_card_callback_service,
        ):
            yield result

    @filter.platform_adapter_type(filter.PlatformAdapterType.LARK)
    async def on_lark_message(self, event: AstrMessageEvent):
        expectation = self.receive_registry.peek(event)
        if expectation is None:
            return

        service = self._get_receive_service(expectation)
        if service is None:
            self.receive_registry.clear(event.session_id)
            return

        if service.expected_platform_event_type:
            return

        if self.receive_registry.is_arming_message(event, expectation):
            return

        if not service.matches(event):
            self.receive_registry.clear(event.session_id)
            event.stop_event()
            yield event.plain_result(service.build_mismatch_message(event))
            return

        self.receive_registry.clear(event.session_id)

        try:
            result = await service.handle_received_event(event)
        except LarkDemoError as exc:
            event.stop_event()
            yield event.plain_result(str(exc))
            return

        event.stop_event()
        yield event.plain_result(result)

    @filter.platform_event_type("card.action.trigger")
    async def on_lark_card_callback(self, event: AstrMessageEvent):
        expectation = self.receive_registry.peek(event)
        if expectation is None:
            return

        service = self._get_receive_service(expectation)
        if service is None or service.scenario_key != "receive_card_callback":
            return

        self.receive_registry.clear(event.session_id)

        try:
            result = await service.handle_received_event(event)
        except LarkDemoError as exc:
            event.stop_event()
            yield event.plain_result(str(exc))
            return

        event.stop_event()
        yield event.plain_result(result)

    async def terminate(self) -> None:
        logger.info("astrbot_plugin_feishu_message_demo_zh unloaded")
