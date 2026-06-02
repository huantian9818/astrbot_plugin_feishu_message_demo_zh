"""把所有教学 service 统一从一个地方导出。

插件入口只需要从这个模块导入，就能让新手在一个文件里看见完整的 service 列表。
"""

from .base_lark_service import (  # 导出公共基类和错误类型。
    BaseLarkService,
    BaseReceiveDemoService,
    LarkDemoError,
)
from .debug_event_service import DebugEventService  # 导出事件调试 service。
from .help_service import HelpService  # 导出帮助文本 service。
from .receive_audio_service import ReceiveAudioService  # 导出音频接收示例。
from .receive_card_callback_service import (  # 导出卡片回调接收示例。
    ReceiveCardCallbackService,
)
from .receive_file_service import ReceiveFileService  # 导出文件接收示例。
from .receive_image_service import ReceiveImageService  # 导出图片接收示例。
from .receive_post_service import ReceivePostService  # 导出 post 接收示例。
from .receive_registry_service import (  # 导出两步式接收状态对象。
    ReceiveExpectation,
    ReceiveRegistryService,
)
from .receive_text_service import ReceiveTextService  # 导出文本接收示例。
from .receive_video_service import ReceiveVideoService  # 导出视频接收示例。
from .send_audio_service import SendAudioService  # 导出音频发送示例。
from .send_card_json_service import SendCardJsonService  # 导出卡片 JSON 发送示例。
from .send_card_template_service import (  # 导出模板卡片发送示例。
    SendCardTemplateService,
)
from .send_file_service import SendFileService  # 导出文件发送示例。
from .send_image_service import SendImageService  # 导出图片发送示例。
from .send_interactive_content_service import (  # 导出原始 interactive 示例。
    SendInteractiveContentService,
)
from .send_post_service import SendPostService  # 导出富文本 post 发送示例。
from .send_text_service import SendTextService  # 导出文本发送示例。
from .send_video_service import SendVideoService  # 导出视频发送示例。

__all__ = [
    "BaseLarkService",
    "BaseReceiveDemoService",
    "DebugEventService",
    "HelpService",
    "LarkDemoError",
    "ReceiveExpectation",
    "ReceiveAudioService",
    "ReceiveCardCallbackService",
    "ReceiveFileService",
    "ReceiveImageService",
    "ReceivePostService",
    "ReceiveRegistryService",
    "ReceiveTextService",
    "ReceiveVideoService",
    "SendAudioService",
    "SendCardJsonService",
    "SendCardTemplateService",
    "SendFileService",
    "SendImageService",
    "SendInteractiveContentService",
    "SendPostService",
    "SendTextService",
    "SendVideoService",
]
