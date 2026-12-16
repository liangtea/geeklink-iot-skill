# Geeklink IoT Skill

用豆包查询 Geeklink 家庭、房间和设备，控制授权范围内的插座和墙壁开关。

## 在豆包工作对话中粘贴 Key

在支持本地执行和网络访问的豆包工作模式中，导入 `skills/geeklink-iot`。可以先把本仓库地址发给豆包，请它安装 Geeklink IoT Skill。确认技能已加载后，在同一对话粘贴完整的 `gl_iot_...` 原始 Key，并说「用 Geeklink 列出我家的设备」。

这条路径使用 Skill 自带的 Python 3 脚本，依赖豆包客户端允许执行脚本。对话中的 Key 可能保留在聊天记录里，联调可以使用单独签发、可撤销的 Key。

## 豆包电脑版 MCP 配置

1. 在「插件·技能·伙伴」中打开「插件」，添加自定义插件，名称填 Geeklink。
2. 传输选择 HTTP，服务器 URL 填 `https://api.geeklink.com.cn/iot/io-api.php`。
3. 在自定义 Headers 中添加 `Authorization`，值填 `Bearer <你的 Geeklink API Key>`。使用签发时返回的完整 `gl_iot_...` Key，控制设备需要开通控制权限。
4. 保存并启用插件，打开新对话，先说「用 Geeklink 列出我家有哪些设备」。确认设备名称后，再发开关指令。

如客户端支持导入 Skill，可另外导入 `skills/geeklink-iot`。Skill 提供使用说明，设备操作由 MCP 服务执行。仓库链接可以用于共享安装步骤。

Geeklink API Key 授权的是 Geeklink 账号下的设备。涂鸦智能 App 的设备需要另接涂鸦的服务和凭据。

## 企业插件

`plugin.json`、`mcp.json` 和 `skills/` 可作为企业插件模板。实测完成后再按豆包开放平台的流程分发，凭据在豆包的插件配置里按客户填写。

## 按通道名控制

新版本设备列表会在 `channel_names` 返回墙壁开关各路的名称与路号。例如可以直接说「打开餐厅灯」。如果同名命中多个目标，先补充房间或开关名称。该功能需要服务器部署支持 `channel_names` 的新版接口。
