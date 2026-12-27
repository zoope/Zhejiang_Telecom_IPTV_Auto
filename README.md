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

## 上游删除保护

定时任务以仓库中已发布的 M3U 为基准，按完整频道名和去掉查询参数的直播源比对。上游删除、改名或换源时保留旧条目，新增的条目仍按新频道规则处理，因此换源期间可能暂时出现同名频道。若只是原回看信息消失，保留原回看。待核对的名称写入 pending_review.json，恢复后自动清除对应提示。

本地核对时分别测试直播、回看和替代源。网络异常时保留待复测。确认需要移除后，从已发布 M3U 手动移除对应旧条目或失效回看参数，再运行 `python generate_m3u.py --review pending_review.json`，核对并一起提交。删除提示文件本身不会移除频道。
