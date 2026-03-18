# 🤖 Speed Bot 自动续期

每天早上 1:00（北京时间）自动发送 `/renew` 给 @Speed01_Bot。

## 📋 GitHub Secrets 配置

进入 repo → Settings → Secrets and variables → Actions，添加以下 3 个 secret：

### API_ID & API_HASH

1. 打开 [my.telegram.org](https://my.telegram.org)
2. 用手机号登录
3. 点击 **API development tools**
4. 填写 App title（随便填）和 Short name，Platform 选 Desktop
5. 创建后获取 `api_id` 和 `api_hash`

### SESSION_STRING

本地运行一次生成：

```bash
pip install telethon python-socks[asyncio]
python setup_session.py
```

按提示输入手机号 + 验证码 + 两步验证密码，复制输出的 session string。

> ⚠️ 国内需要配置代理，修改 `setup_session.py` 中的 PROXY 变量

## 🚀 部署步骤

1. Fork 或 clone 本仓库
2. 配置上面 3 个 Secrets
3. 进入 Actions → Daily Speed Bot Renew → Run workflow 手动测试一次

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
