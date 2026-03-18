# 🤖 Speed Bot 自动续期

每天早上 1:00（北京时间）自动发送 `/renew` 给 @speed_bot。

## 📋 GitHub Secrets 配置

进入 repo → Settings → Secrets and variables → Actions，添加：

| Secret 名称 | 值 |
|-------------|-----|
| `API_ID` | `30953249` |
| `API_HASH` | `fa2b750ef7a314b87dff0af2d82989b7` |
| `SESSION_STRING` | （见下方） |

### SESSION_STRING

```
1BVtsOLcBu0LkX8XkZODO6_8EZ0HV8T33pwYNefrVgyujNzKNuFCIrzPWmKT7W-rgi-sEMLkESbdFZWsUDlNRpgZCpDIIA2Gx7E5c5at-TETa0XYE0_OUjQ-4x88cOnJovDcM-fvBfeDjWXFrz471RZA3uhfPJOsHAx-RRf21at36vTom9g5mB05U55xlMYW2i6-MoDUWEaoZz_RlweaVGT7UKrULUt5RToOgkGmAdy4rC4ZBOrpbnl2J5Z8Q_goh1EvIR-ezvC9O_bepDPkQPfsOEfH7Ql_THwCP8rMnwRjs_1IrrL77dcpyJAGBv6VDcNT7zmVlqRTd3PlUFg7KdoOiwvuyBJk=
```

## 🚀 部署步骤

1. 在 GitHub 创建新 repo（如 `speed-bot-renew`）
2. 把本目录所有文件 push 上去
3. 配置上面 3 个 Secrets
4. 进入 Actions → Daily Speed Bot Renew → Run workflow 手动测试一次

## ⏰ 定时

- **北京时间** 每天 01:00
- **UTC** 每天 17:00

## 📁 文件说明

```
speed-bot-renew/
├── .github/workflows/renew.yml  # GitHub Actions 定时任务
├── renew.py                     # 主脚本
├── requirements.txt             # Python 依赖
└── README.md                    # 本文件
```
