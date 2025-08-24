import schedule
import time
from datetime import datetime

from mail_fetcher import fetch_all_emails
from llm_processor import format_emails_for_llm, get_summary_from_llm
from notifier import send_wechat_notification
import config 

def job():
    print(f"\n===== 开始执行定时任务：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} =====")   
    all_emails = fetch_all_emails(
        pop3_server=config.POP3_SERVER,
        pop3_port=config.POP3_PORT,
        username=config.EMAIL_USERNAME,
        password=config.EMAIL_PASSWORD
    )    
    if not all_emails:
        print("没有新邮件，本次任务结束。")
        return

    print(f"获取到 {len(all_emails)} 封邮件，准备生成摘要...")
    email_block = format_emails_for_llm(all_emails)
    summary = get_summary_from_llm(email_block)
    
    print("摘要生成完毕，正在发送通知...")
    send_wechat_notification(config.WECHAT_WEBHOOK_URL, summary)
    
    print(f"===== 本次任务执行完毕：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} =====")


def main():
    """
    主执行函数，负责设置和运行定时任务。
    """
    print("===== AI 邮件助手已启动，等待定时任务触发... =====")
    
    schedule.every().day.at("08:30").do(job)
    while True:
        schedule.run_pending()
        time.sleep(1) 

if __name__ == '__main__':
    job() 
    
    main()