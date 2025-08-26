import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 配置日志
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)

# 专注模式状态
user_focus_status = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """发送开始消息"""
    await update.message.reply_text(
        '你好！我是专注助手机器人 🤖\n'
        '使用 /focus 开始专注模式\n'
        '使用 /break 结束专注模式\n'
        '使用 /status 查看当前状态'
    )

async def focus(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """开始专注模式"""
    user_id = update.effective_user.id
    user_focus_status[user_id] = True
    
    await update.message.reply_text(
        '🎯 专注模式已开启！\n'
        '现在是专注时间，请保持专注。\n'
        '使用 /break 结束专注模式。'
    )

async def break_focus(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """结束专注模式"""
    user_id = update.effective_user.id
    user_focus_status[user_id] = False
    
    await update.message.reply_text(
        '🎉 专注模式已结束！\n'
        '休息一下吧，你做得很棒！\n'
        '使用 /focus 重新开始专注。'
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """查看当前状态"""
    user_id = update.effective_user.id
    is_focused = user_focus_status.get(user_id, False)
    
    if is_focused:
        status_text = '🎯 当前状态：专注中'
    else:
        status_text = '😴 当前状态：休息中'
    
    await update.message.reply_text(status_text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """处理普通消息"""
    user_id = update.effective_user.id
    is_focused = user_focus_status.get(user_id, False)
    
    if is_focused:
        await update.message.reply_text(
            '🤫 你现在正在专注模式中！\n'
            '请保持专注，使用 /break 如果需要休息。'
        )
    else:
        await update.message.reply_text(
            '你好！使用 /focus 开始专注，或者 /help 查看帮助。'
        )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """显示帮助信息"""
    help_text = (
        '🤖 专注助手机器人帮助\n\n'
        '命令列表：\n'
        '/start - 开始使用机器人\n'
        '/focus - 开启专注模式\n'
        '/break - 结束专注模式\n'
        '/status - 查看当前状态\n'
        '/help - 显示此帮助信息\n\n'
        '专注模式可以帮助你保持专注，避免分心。'
    )
    await update.message.reply_text(help_text)

def main():
    """主函数"""
    # 从环境变量获取token
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        logger.error("请设置 TELEGRAM_BOT_TOKEN 环境变量")
        return
    
    # 创建应用
    application = Application.builder().token(token).build()
    
    # 添加处理器
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("focus", focus))
    application.add_handler(CommandHandler("break", break_focus))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    logger.info("机器人启动中...")
    
    # 运行机器人
    application.run_polling()

if __name__ == '__main__':
    main()
