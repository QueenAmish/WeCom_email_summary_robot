import os
from dotenv import load_dotenv

load_dotenv()

POP3_SERVER = 'pop.qq.com'
POP3_PORT = 995
EMAIL_USERNAME = os.getenv('EMAIL_USERNAME', 'your_email@example.com')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', 'your_email_password')

WECHAT_WEBHOOK_URL = os.getenv('WECHAT_WEBHOOK_URL', 'your_wechat_webhook_url')

OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY') # API Key 是必须的，所以不设默认值
YOUR_SITE_URL = os.getenv('YOUR_SITE_URL', 'http://localhost')
YOUR_APP_NAME = os.getenv('YOUR_APP_NAME', 'AI-Mail-Assistant')


if not EMAIL_USERNAME or 'your_email' in EMAIL_USERNAME:
    raise ValueError("请在 .env 文件中设置有效的 EMAIL_USERNAME")
    
if not EMAIL_PASSWORD or 'your_email_password' in EMAIL_PASSWORD:
    raise ValueError("请在 .env 文件中设置有效的 EMAIL_PASSWORD")
    
if not WECHAT_WEBHOOK_URL or 'your_wechat' in WECHAT_WEBHOOK_URL:
    raise ValueError("请在 .env 文件中设置有效的 WECHAT_WEBHOOK_URL")

if not OPENROUTER_API_KEY:
    raise ValueError("请在 .env 文件中设置有效的 OPENROUTER_API_KEY")

print("✅ 配置加载成功！")