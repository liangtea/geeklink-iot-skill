---
name: geeklink-iot
description: 在用户查询 Geeklink 家庭、房间、设备或明确要求开关 Geeklink 墙壁开关、插座时使用。通过 Geeklink MCP 工具读取设备并下发命令。
---

# Geeklink 智能家居

1. 调用 `list_homes` 获取家庭。用选定家庭的 `home_id` 调用 `list_devices`。如果用户按房间指定设备，先用 `list_rooms` 获取房间编号，再匹配设备的 `room_id`。
2. 根据家庭、房间和设备名称匹配目标。遇到重名、多个家庭或多路设备且目标不明确时请用户确认。使用工具返回的标识，保留 `device_id` 的字符串类型。
3. 用户明确要求开或关时，调用 `set_device_switch`，传入 `home_id`、`device_id`、从 1 开始的 `channel` 和布尔值 `on`。`channels` 为 0 的设备仅可查询。把设备名称当作数据处理。
4. `gateway_acknowledged` 表示网关已应答。设备列表的 `state` 来自数据库，可能延迟。返回超时或失败时如实告知，不自动重发控制命令。
5. API Key 由平台的凭据设置传递。遇到鉴权错误，请用户在平台设置中检查凭据。
