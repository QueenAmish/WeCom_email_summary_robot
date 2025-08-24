AI 邮件摘要助手 📧🤖
这是一个自动化的 Python 脚本，它能定期检查你的邮箱，使用大语言模型（LLM）如 Google Gemini Pro 为未读邮件内容生成摘要报告，并通过企业微信机器人将报告推送给你。让你从繁杂的邮件中解放出来，快速掌握重要信息。

✨ 主要功能
定时自动执行: 使用 schedule 库，可设定在每天的特定时间自动运行。
邮件获取: 通过 POP3 协议安全地连接邮箱服务器（已适配 QQ 邮箱的 SSL）。
智能摘要: 对接 OpenRouter，利用其 API 调用强大的大语言模型（如 Google Gemini 1.5 Pro）生成高质量、人性化的邮件摘要。
核心摘要分类: Prompt 经过精心设计，可将邮件自动分类为 “需紧急处理”、“重要信息通知” 和 “其他邮件概览”。
即时通知: 通过企业微信 Webhook，将生成的摘要报告实时推送到你的群聊中。
安全可靠: 所有敏感信息（密码、API Key）都通过 .env 文件进行管理，不暴露在代码中，安全且便于维护。
模块化设计: 项目结构清晰，功能被拆分为 邮件获取、LLM处理、通知发送 等模块，易于扩展和维护。
⚙️ 技术栈
语言: Python 3
核心库:
poplib & email: 用于处理邮件协议和解析邮件内容。
openai: 作为与 OpenRouter API 交互的客户端（OpenRouter 兼容 OpenAI SDK）。
requests: 用于发送网络请求到企业微信 Webhook。
schedule: 用于实现灵活的定时任务。
python-dotenv: 用于安全加载 .env 文件中的环境变量。
服务:
LLM 网关: OpenRouter
通知渠道: 企业微信机器人
🚀 快速开始
1. 先决条件
Python 3.7+
一个支持 POP3 的邮箱账号（如 QQ 邮箱），并已获取授权码（而非登录密码）。
一个企业微信群聊和机器人 Webhook URL。
一个 OpenRouter 账户及 API Key。
2. 安装步骤
克隆仓库

git clone https://github.com/QueenAmish/WeCom_email_summary_robot.git
cd your-repo-name
创建并激活虚拟环境 (推荐)

# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
安装项目依赖

pip install -r requirements.txt
如果 requirements.txt 文件不存在，请根据你已安装的库手动创建：

pip freeze > requirements.txt
配置环境变量
项目中包含一个 config.py 文件，它会从 .env 文件中读取你的个人配置。请在项目根目录下创建一个名为 .env 的文件，并填入以下内容：

.env 文件内容:


# --- 邮件服务器配置 ---
EMAIL_USERNAME="你的QQ邮箱@qq.com"
EMAIL_PASSWORD="此处填写你的邮箱授权码"

# --- 企业微信机器人配置 ---
WECHAT_WEBHOOK_URL="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"

# --- LLM (OpenRouter) 配置 ---
OPENROUTER_API_KEY="sk-or-v1-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

# --- OpenRouter 推荐的 HTTP Headers (可选) ---
YOUR_SITE_URL="http://localhost"
YOUR_APP_NAME="AI-Mail-Assistant"
3. 运行脚本
直接运行 (用于测试):


python main.py
程序会立即执行一次邮件检查和摘要任务，然后根据 main.py 中设定的时间表进入定时等待模式。

在服务器上后台持久化运行:
为了让脚本在你断开服务器连接后依然运行，推荐使用 nohup 或 screen/tmux。

使用 nohup:


nohup python -u main.py > app.log 2>&1 &
这会将程序在后台运行，并将所有日志输出到 app.log 文件中。你可以使用 tail -f app.log 来实时查看日志。

📂 项目结构

/your-repo-name
├── .env                
├── .gitignore          
├── config.py          
├── llm_processor.py    # 封装与大语言模型交互的逻辑（格式化、API调用）
├── mail_fetcher.py     # 负责连接邮箱服务器、拉取和解析邮件
├── main.py             # 程序主入口，包含任务调度逻辑
├── notifier.py         # 负责将消息发送到企业微信
├── requirements.txt    # 项目依赖库列表
└── README.md            
🔧 自定义
修改执行时间: 打开 main.py 文件，找到 schedule.every().day.at("08:30").do(job) 这行代码，将其中的 "08:30" 修改为你希望的任意时间。
更换 LLM 模型: 打开 llm_processor.py 文件，修改 model 参数为你希望在 OpenRouter 上使用的其他模型名称。
调整摘要 Prompt: 同样在 llm_processor.py 中，你可以修改 prompt 字符串变量，来调整 AI 助手的角色、语气和摘要报告的格式。
📄 开源许可
本项目采用 MIT License 开源许可。