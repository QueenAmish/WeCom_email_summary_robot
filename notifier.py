import requests
import json 

def send_wechat_notification(webhook_url,summary_report):
    formatted_content = f"""## 每日邮件摘要 \n{summary_report}"""
    
    payload={
        "msgtype":"markdown",
        "markdown":{
            "content":formatted_content
        }
    }
    
    headers={"Content_type":"application/json"}
    
    try:
        response=requests.post(webhook_url,data=json.dumps(payload),headers=headers,timeout=15)
        response.raise_for_status()
        result=response.json()
        if result.get("errcode")==0:
            print("报告发送成功！")
        else:
            print(f"报告发送失败！错误信息：{result.get('errmsg')}")
    except Exception as e:
        print(f"发送通知时发生失败：{e}")