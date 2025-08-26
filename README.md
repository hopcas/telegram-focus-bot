# Telegram专注助手机器人

这是一个帮助用户保持专注的Telegram机器人，部署在Render平台上。

## 功能特性

- 🎯 专注模式开启/关闭
- 📊 专注状态查看
- 💬 友好的用户交互
- 🔄 状态持久化

## 部署到Render

请按照 `render_deploy_guide.md` 中的详细步骤进行部署。

## 使用方法

### 命令列表
- `/start` - 开始使用机器人
- `/focus` - 开启专注模式
- `/break` - 结束专注模式
- `/status` - 查看当前状态
- `/help` - 显示帮助信息

## 环境变量

- `TELEGRAM_BOT_TOKEN` - 你的Telegram机器人令牌

## 技术栈

- Python 3.x
- python-telegram-bot 13.7
- Render平台
