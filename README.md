# status 服务器状态页

每 30 分钟由 GitHub Actions 自动探活一次我的几台服务器，结果写进 `status.json`，网页读它显示红绿点。

在线看：https://suzhe917-ui.github.io/status/

探活方式：从外部连一下端口/发个 HTTP 请求，只读检查，不登录、不动任何服务器配置。服务器地址存在仓库 Secrets 里，页面上不显示。
