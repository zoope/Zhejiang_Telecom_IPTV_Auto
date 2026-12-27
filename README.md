# Zhejiang Telecom IPTV 自动更新 M3U

本仓库每天从 [LionixQ/Zhejiang_Telecom_IPTV](https://github.com/LionixQ/Zhejiang_Telecom_IPTV) 的 `Zhejiang_Multicast.csv` 读取频道列表，生成 `Zhejiang_Telecom_IPTV.m3u`。GitHub Actions 也可以手动运行（Actions → Update M3U → Run workflow）。

公开 M3U 只保存相对 RTP 地址和相对 Logo 路径，不包含部署域名。由 rtp2httpd 加载后，根据实际访问域名生成播放地址：

- 组播地址：`rtp://组播地址:端口`
- Logo 路径：`/Logo/频道.png`
- EPG：`https://myepg.org/EPG/Zhejiang_Unicast.xml.gz`
- FCC：绍兴电信华为平台 `115.233.42.69:8027`，直播地址附加 `?fcc=115.233.42.69:8027&fcc-type=huawei`
- 每次更新读取上游单播 CSV。新增频道默认只发布直播。回看候选须经本地验证，再将完整频道名和 replay_key 生成的指纹加入 approved_replays.json。频道名、组播源或回看地址变更后需重新确认。初始名单沿用此前 58 条回看记录。

订阅地址使用 GitHub Raw：

```text
https://raw.githubusercontent.com/<你的用户名>/<仓库名>/main/Zhejiang_Telecom_IPTV.m3u
```

频道源和地址仅适用于已获得运营商授权的 IPTV 网络环境，请遵守相关服务协议和当地法律法规。
