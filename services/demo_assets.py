"""生成教学示例需要的本地资源文件。

这个文件把演示资源统一放到 AstrBot 的临时目录里，
这样插件目录本身不会混进大文件，更利于阅读和打包。
"""

from __future__ import annotations  # 让类型注解延迟到运行时再求值。

import asyncio  # 把阻塞下载任务转移到线程里执行。
import base64  # 解码内嵌的 PNG 示例图片。
import math  # 生成一个简单正弦波，做 WAV 音频演示。
import shutil  # 检测系统 PATH 里是否存在 ffmpeg。
import struct  # 把 PCM 采样打包成 WAV 字节流。
import urllib.request  # 下载公开 MP4 视频示例。
import wave  # 在不依赖外部库的情况下写标准 WAV 文件。
from pathlib import Path  # 安全地管理本地路径。

from astrbot.core.utils.astrbot_path import (  # 复用 AstrBot 的临时目录。
    get_astrbot_temp_path,
)

from .base_lark_service import LarkDemoError  # 统一向上抛教学级错误。


class DemoAssetBuilder:
    """为 demo 生成或下载可复用的小型资源文件。"""

    # 用一段体积较小的公开 MP4 作为视频示例。
    SAMPLE_VIDEO_URL = (
        "https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4"
    )

    # 内嵌一张极小的 PNG，保证图片示例零准备成本。
    _PNG_BASE64 = (
        "iVBORw0KGgoAAAANSUhEUgAAAIAAAACACAIAAABMXPacAAAA9ElEQVR4nO3RQQ0AIBDAsAP/"
        "nunGJQOa3Cno0jXXA35hdMToiNERoyNGR4yOGB0xOmJ0xOiI0RGjI0ZHjI4YHTE6YnTE6IjREaMj"
        "RkeMjhgdMTpidMToiNERoyNGR4yOGB0xOmJ0xOiI0RGjI0ZHjI4YHTE6YnTE6IjREaMjRkeMjhgd"
        "MTpidMToiNERoyNGR4yOGB0xOmJ0xOiI0RGjI0ZHjI4YHTE6YnTE6IjREaMjRkeMjhgdMTpidMTo"
        "iNERoyNGR4yOGB0xOmJ0xOiI0RGjI0ZHjI4YHTE6YnSkNQDbP1Oo1wAAAABJRU5ErkJggg=="
    )

    def __init__(self) -> None:
        # 建一个专门的子目录，把教学资源都集中放在这里。
        self.demo_dir = Path(get_astrbot_temp_path()) / "astrbot_lark_message_demo"
        self.demo_dir.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def ffmpeg_available() -> bool:
        """判断当前运行环境里能不能找到 ffmpeg。"""
        return shutil.which("ffmpeg") is not None

    def ensure_text_file(self) -> Path:
        """在文件发送示例第一次运行时创建一个小文本文件。"""
        path = self.demo_dir / "sample_readme.txt"
        if not path.exists():
            path.write_text(
                (
                    "AstrBot 飞书消息教学插件示例文件。\n"
                    "当你开始编写自己的业务插件时，可以把这个文件替换成真实业务文件。\n"
                ),
                encoding="utf-8",
            )
        return path

    def ensure_image_file(self) -> Path:
        """在图片示例第一次运行时生成一张小 PNG。"""
        path = self.demo_dir / "sample_image.png"
        if not path.exists():
            path.write_bytes(base64.b64decode(self._PNG_BASE64))
        return path

    def ensure_audio_file(self) -> Path:
        """生成一个 16 kHz 单声道 WAV，供音频发送示例使用。"""
        path = self.demo_dir / "sample_audio.wav"
        if path.exists():
            return path

        sample_rate = 16000  # 这是语音场景里很常见的一档采样率。
        duration_seconds = 1.0  # 控制文件足够短，保证 demo 轻量。
        frequency = 440.0  # 用标准 A 音作为示例频率。
        amplitude = 16000  # 保持波形在 16-bit PCM 的安全范围内。
        total_frames = int(sample_rate * duration_seconds)

        with wave.open(str(path), "wb") as wav_file:
            wav_file.setnchannels(1)  # 生成单声道 WAV。
            wav_file.setsampwidth(2)  # 每个采样点用 16-bit。
            wav_file.setframerate(sample_rate)  # 设置播放采样率。

            frames = bytearray()  # 先把所有 PCM 帧累计起来。
            for idx in range(total_frames):
                value = int(
                    amplitude * math.sin(2.0 * math.pi * frequency * idx / sample_rate)
                )
                frames.extend(struct.pack("<h", value))

            wav_file.writeframes(bytes(frames))

        return path

    async def ensure_video_file(self) -> Path:
        """第一次运行视频示例时下载一段公开 MP4。"""
        path = self.demo_dir / "sample_video.mp4"
        if path.exists():
            return path

        try:
            # urllib 是阻塞式的，所以放到线程里执行，避免卡住事件循环。
            await asyncio.to_thread(self._download_video, path)
        except Exception as exc:  # noqa: BLE001
            raise LarkDemoError(
                "下载示例视频失败。请检查当前网络，或者把 services/demo_assets.py 里的 "
                "SAMPLE_VIDEO_URL 换成你自己的 MP4 地址。"
            ) from exc

        return path

    def _download_video(self, path: Path) -> None:
        """执行真正的阻塞式 MP4 下载请求。"""
        request = urllib.request.Request(
            self.SAMPLE_VIDEO_URL,
            headers={"User-Agent": "AstrBot-Lark-Demo"},
        )

        with urllib.request.urlopen(request, timeout=20) as response:
            path.write_bytes(response.read())
