# Geeklink IoT Skill

用支持工具调用的 AI 客户端查询 Geeklink 家庭、房间和设备，控制授权范围内的插座和墙壁开关。所有客户端使用同一个 Geeklink 服务和同一套工具。

## 选择接入方式

| 客户端 | 接入方式 |
| --- | --- |
| 豆包工作 / 电脑版 | 支持脚本执行时可导入 Skill 后在对话中粘贴 Geeklink Key。也可在「插件·技能·伙伴」中添加 HTTP 自定义插件并配置请求头。 |
| 千问办公 | 在「扩展 → 连接器」中粘贴 JSON 配置，使用仓库中的 `mcp.json` 作为模板，按下面的方式补充凭据。 |
| Qwen Code | 可导入 `skills/geeklink-iot`，或在本机 `settings.json` 的 `mcpServers` 中配置 Geeklink。参见下方配置说明。 |
| DeepSeek | 用能运行 Skill 或调用 MCP 的客户端，并在该客户端选择 DeepSeek 模型。自建应用也可以用 DeepSeek 的工具调用，让应用执行 Geeklink 请求并返回结果。 |
| 其他 AI 客户端 | 支持导入和执行 Skill，或支持带自定义请求头的远程 MCP，即可按相应方式接入。 |

客户端没有 Skill 执行或外部工具入口时，粘贴链接和 Key 只能提供对话信息。以上为接入方式说明，客户端入口以实际版本为准。

## 在对话中粘贴 Key

将仓库地址发给支持本地执行和联网的 AI 客户端，请它安装 `skills/geeklink-iot`。确认 Skill 已加载后，在同一对话粘贴完整的 `gl_iot_...` 原始 Key，并说「用 Geeklink 列出我家的设备」。

这条路径使用 Skill 自带的 Python 3 脚本。客户端需要能把请求通过标准输入交给脚本。对话中的 Key 可能保留在聊天记录里，联调可使用单独签发、可撤销的 Key。

## 使用远程 MCP

- 服务名填 `Geeklink`，传输选 HTTP（Streamable HTTP）。
- 服务地址填 `https://api.geeklink.com.cn/iot/io-api.php`。
- 添加请求头 `Authorization`，值填 `Bearer <你的 Geeklink API Key>`。控制设备需要带控制权限的 Key。
- 保存并启用后，先问「用 Geeklink 列出我家有哪些设备」。

千问办公等支持 JSON 导入的客户端，可在本机复制 `mcp.json`，给 `mcpServers.geeklink-iot` 添加 `"headers": {"Authorization": "Bearer <你的 Geeklink API Key>"}`。Qwen Code 使用 `httpUrl` 作为 Streamable HTTP 地址字段，并可通过 `headers` 设置认证头。凭据应留在本机或客户端的凭据设置中。

[豆包与千问办公配置示例](https://docs.toapis.cn/docs/zh/integrations/mcp) · [Qwen Code MCP 文档](https://github.com/QwenLM/qwen-code/blob/main/docs/users/features/mcp.md) · [DeepSeek 工具调用文档](https://api-docs.deepseek.com/guides/tool_calls/)

## 按通道名控制

设备列表的 `channel_names` 包含墙壁开关各路的名称与路号。可直接说「打开餐厅灯」。如果同名命中多个目标，先补充房间或开关名称。此功能需要服务器部署返回 `channel_names` 的版本。

Geeklink API Key 授权的是 Geeklink 账号下的设备。涂鸦智能 App 的设备需要另接涂鸦的服务和凭据。

## 豆包企业插件

`plugin.json`、`mcp.json` 和 `skills/` 可作为豆包企业插件模板。按豆包开放平台流程预览和分发，并在插件配置里按客户填写凭据。
