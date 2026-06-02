# AI 协作说明

这份文档是专门写给 AI 和让 AI 协助开发插件的人看的。

## 1. 先理解这个 demo 的设计目标

这个 demo 的目标不是追求最短代码，而是追求：

- 每一种飞书消息类型都有一个独立样例
- 每一种接收类型都有一个独立样例
- 每个样例文件都足够短，方便局部修改
- 插件入口只做调度，不把所有逻辑都堆在 `main.py`

## 2. AI 读代码时应该优先看哪些文件

推荐顺序：

1. `README.md`
2. `docs/quick-start-zh.md`
3. `main.py`
4. `services/base_lark_service.py`
5. `services/receive_registry_service.py`
6. 当前任务相关的 `services/send_*.py` 或 `services/receive_*.py`

## 3. 如果任务是“新增一种发送类型”

AI 应该遵循这套模式：

1. 先参考最接近的 `services/send_*.py`
2. 新建一个新的 `services/send_xxx_service.py`
3. 在 `services/__init__.py` 导出它
4. 在 `main.py` 的 `__init__` 里实例化它
5. 在 `main.py` 里注册一个新的命令入口
6. 让命令最终复用 `_send_chain_or_error()`

## 4. 如果任务是“新增一种接收类型”

AI 应该遵循这套模式：

1. 新建一个新的 `services/receive_xxx_service.py`
2. 设置 `command_name`
3. 设置 `scenario_key`
4. 设置 `expected_raw_message_type` 或 `expected_platform_event_type`
5. 实现 `build_arm_message()`
6. 实现 `handle_received_event()`
7. 在 `services/__init__.py` 导出它
8. 在 `main.py` 中注册命令并加入 `receive_services`

## 5. 如果任务和飞书卡片有关

AI 应该先区分三种情况：

- 要发 schema 2.0 卡片：参考 `SendCardJsonService`
- 要发模板卡片：参考 `SendCardTemplateService`
- 要收卡片点击回调：参考 `ReceiveCardCallbackService`

## 6. AI 修改时应尽量保持的约束

- 不要把所有逻辑重新塞回 `main.py`
- 不要把多个消息类型混成一个超大 service 文件
- 尽量延续“一个类型一个文件”的教学结构
- 优先复用 `BaseLarkService` 的公共方法
- 如果要做两步式接收，继续使用 `ReceiveRegistryService`

## 7. AI 最容易犯的错

- 忘记判断当前平台是不是 `lark`
- 把命令消息本身当成“两步式接收”的下一条消息
- 误把富文本 `post` 和普通 `text` 混为一谈
- 忘记模板卡片需要真实的 `template_id`
- 忘记卡片点击回调依赖 `card.action.trigger`
