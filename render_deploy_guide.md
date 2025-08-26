# Telegram机器人部署到Render指南

## 步骤1：准备GitHub仓库

您已经有了GitHub仓库：https://github.com/hopcas/telegram-focus-bot

现在需要将这些新的Render配置文件上传到您的仓库中。

### 上传文件到GitHub

1. 访问您的GitHub仓库：https://github.com/hopcas/telegram-focus-bot

2. **删除旧的Railway相关文件**（可选，为了保持仓库整洁）：
   - `railway.json`
   - `railway.toml` 
   - `Procfile`

3. **上传以下新文件**：
   - `main.py`（替换现有的）
   - `requirements.txt`（替换现有的）
   - `render.yaml`（新文件，Render配置）
   - `README.md`（新文件）
   - `.gitignore`（新文件）

## 步骤2：注册并登录Render

1. 访问 https://render.com
2. 点击 **"Get Started for Free"**
3. 使用GitHub账户登录（推荐）

## 步骤3：创建新服务

1. 在Render仪表板中，点击 **"New +"**
2. 选择 **"Web Service"**
3. 连接您的GitHub账户（如果还未连接）
4. 选择仓库：`hopcas/telegram-focus-bot`
5. 点击 **"Connect"**

## 步骤4：配置服务设置

### 基本设置
- **Name**: `telegram-focus-bot`（或任何您喜欢的名称）
- **Region**: 选择最近的区域（如Singapore）
- **Branch**: `main`
- **Root Directory**: 留空
- **Runtime**: `Python 3`

### 构建和部署设置
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python main.py`

### 计划设置
- 选择 **"Free"** 计划（每月免费750小时）

## 步骤5：设置环境变量

在服务配置页面的 **"Environment Variables"** 部分：

1. 点击 **"Add Environment Variable"**
2. **Key**: `TELEGRAM_BOT_TOKEN`
3. **Value**: 粘贴您的Telegram机器人令牌
4. 点击 **"Add"**

## 步骤6：部署

1. 检查所有设置无误后，点击 **"Create Web Service"**
2. Render将开始构建和部署您的应用
3. 等待部署完成（通常需要2-5分钟）

## 步骤7：验证部署

1. 部署成功后，在Render仪表板中查看服务状态
2. 检查日志以确保没有错误
3. 在Telegram中测试您的机器人

## 故障排除

### 常见问题

1. **"TELEGRAM_BOT_TOKEN未设置"错误**
   - 确保在Render中正确设置了环境变量
   - 检查令牌值是否正确

2. **导入错误**
   - 确保`requirements.txt`包含正确的依赖
   - 检查Python版本兼容性

3. **服务不响应**
   - 查看Render日志面板中的错误信息
   - 确保机器人令牌有效

### 查看日志

在Render服务页面：
1. 点击 **"Logs"** 标签
2. 查看实时日志输出
3. 寻找错误信息或启动确认

## 免费套餐限制

- **运行时间**: 每月750小时免费
- **休眠**: 15分钟无活动后服务会休眠
- **唤醒**: 接收到请求时自动唤醒（可能需要几秒钟）

## 保持服务活跃（可选）

如果您需要机器人24/7运行，可以：
1. 升级到付费计划（每月$7起）
2. 使用外部服务定期ping您的应用（如UptimeRobot）

---

完成以上步骤后，您的Telegram机器人就会在Render上正常运行了！
