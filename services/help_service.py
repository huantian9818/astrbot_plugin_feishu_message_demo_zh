"""生成 demo 插件命令帮助文本的 service。"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

from astrbot.api.event import AstrMessageEvent  # 保持和其他 service 一致的签名。


class HelpService:
    """返回所有教学命令的可读总览。"""

    async def handle(self, event: AstrMessageEvent) -> str:
        # 虽然这里暂时不需要 event，但保留参数能让调用约定和别的 service 完全一致。
        _ = event

        # 直接返回一大段面向教学的帮助文本。
        return (
            "AstrBot 飞书 / Lark 消息教学插件命令总览\n"
            "\n"
            "发送示例\n"
            "/lark_send_text          发送最简单的一条文本消息\n"
            "/lark_send_post          发送一条包含文本、@ 和图片的富文本 post\n"
            "/lark_send_image         发送插件本地生成的 PNG 图片\n"
            "/lark_send_file          发送插件本地生成的文本文件\n"
            "/lark_send_audio         发送插件本地生成的 WAV 音频示例\n"
            "/lark_send_video         下载并发送一段 MP4 视频示例\n"
            "/lark_send_card_json     发送新版 schema 2.0 JSON 卡片\n"
            "/lark_send_card_template 发送模板卡片 helper 示例\n"
            "/lark_send_interactive_content 发送 raw interactive content 示例\n"
            "\n"
            "接收示例\n"
            "这些命令都是两步式示例：先执行命令，再发送下一条对应类型的消息。\n"
            "/lark_recv_text          下一条发送普通文本\n"
            "/lark_recv_post          下一条发送飞书富文本 / post\n"
            "/lark_recv_image         下一条发送单独的图片消息\n"
            "/lark_recv_file          下一条发送单独的文件消息\n"
            "/lark_recv_audio         下一条发送单独的语音 / 音频消息\n"
            "/lark_recv_video         下一条发送单独的视频消息\n"
            "/lark_recv_media         /lark_recv_video 的别名\n"
            "/lark_recv_card_callback 下一次收到 card.action.trigger 时解析回调\n"
            "\n"
            "调试\n"
            "/lark_debug_event        输出当前 event 的常用字段\n"
            "\n"
            "注意事项\n"
            "1. 模板卡片和 raw interactive content 需要你先填好模板 ID。\n"
            "2. 音频示例默认使用本地 WAV；如果环境里安装了 ffmpeg，AstrBot 会尝试自动转成 Opus。\n"
            "3. 富文本接收示例关注的是飞书原始 message_type=post，而不是任意混合消息。"
        )
