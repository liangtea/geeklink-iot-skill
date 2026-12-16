# Geeklink IoT Skill

用豆包查询 Geeklink 家庭、房间和设备，控制授权范围内的插座和墙壁开关。

## 豆包电脑版

1. 在「插件·技能·伙伴」中打开「插件」，添加自定义插件，名称填 Geeklink。
2. 传输选择 HTTP，服务器 URL 填 `https://api.geeklink.com.cn/iot/io-api.php`。
3. 在自定义 Headers 中添加 `Authorization`，值填 `Bearer <你的 Geeklink API Key>`。使用签发时返回的完整 `gl_iot_...` Key，控制设备需要开通控制权限。
4. 保存并启用插件，打开新对话，先说「用 Geeklink 列出我家有哪些设备」。确认设备名称后，再发开关指令。

如客户端支持导入 Skill，可另外导入 `skills/geeklink-iot`。Skill 提供使用说明，设备操作由 MCP 服务执行。仓库链接可以用于共享安装步骤。

Geeklink API Key 授权的是 Geeklink 账号下的设备。涂鸦智能 App 的设备需要另接涂鸦的服务和凭据。

## 企业插件

`plugin.json`、`mcp.json` 和 `skills/` 可作为企业插件模板。实测完成后再按豆包开放平台的流程分发，凭据在豆包的插件配置里按客户填写。
