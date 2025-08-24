import os
from openai import OpenAI 

def format_emails_for_llm(emails):
    """将邮件列表格式化为适合 LLM 处理的单个字符串"""
    if not emails:
        return ""
    
    formatted_text = ""
    for i, mail in enumerate(emails, 1):
        formatted_text += f"---\n邮件 {i}:\n"
        formatted_text += f"发件人: {mail['from']}\n"
        formatted_text += f"主题: {mail['subject']}\n"
        formatted_text += "正文摘要: " + mail['body'][:2000] + "...\n"
        
    return formatted_text

def get_summary_from_llm(email_text_block):
    """调用 OpenRouter API 获取邮件摘要"""
    if not email_text_block:
        return "今天没有新邮件需要处理。"

    prompt = f"""
你是一个专业的行政助理。请根据以下我收到的邮件内容，为我生成一份简洁的中文摘要报告。
请注意：如果邮件正文看起来是乱码或者无意义的内容，请直接忽略它。

报告应包含以下部分：
1. **需紧急处理**: 列出需要我立即回复或采取行动的邮件，并注明发件人。
2. **重要信息通知**: 总结那些重要的通知、公告或信息更新。
3. **其他邮件概览**: 简要提及收到的其他非紧急邮件，如订阅、广告、动态更新等。

如果某个部分没有相应的邮件，就忽略该部分。报告应直接明了，不要说任何客套话。

--- 邮件内容如下 ---
{email_text_block}
---
请根据以上内容生成摘要报告。
"""

    print("正在连接 OpenRouter API 并生成摘要...")
    
    try:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            
            api_key=os.getenv("OPENROUTER_API_KEY"),
            
            default_headers={
                "HTTP-Referer": os.getenv("YOUR_SITE_URL", "http://localhost"),
                "X-Title": os.getenv("YOUR_APP_NAME", "AI Mail Assistant"), 
            },
        )
        
        response = client.chat.completions.create(
            model="google/gemini-2.5-pro",  
            
            messages=[
                {"role": "system", "content": "你是一个专业的行政助理。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5, 
            max_tokens=3000
        )
        summary = response.choices[0].message.content
        print("✅ 摘要生成成功！")
        return summary
    
    except Exception as e:
        print(f"❌ 调用 OpenRouter API 时出错: {e}")
        return f"无法生成邮件摘要，调用 API 时出错: {e}"