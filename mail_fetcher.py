import poplib 
import email 
from email.header import decode_header 
import ssl 

def decode_str(s):
    """
    更健壮地解码邮件头主题或发件人。
    - 增加了对空输入的处理。
    - 修正了当 charset 为 None 但 value 为 bytes 时的解码逻辑。
    """
    if not s:
        return ""
    
    try:
        value, charset = decode_header(s)[0]
    except IndexError:
        return str(s) 

    if charset:
        try:
            return value.decode(charset)
        except (UnicodeDecodeError, LookupError): 

            return value.decode('utf-8', errors='ignore')
    
    if isinstance(value, bytes):
        return value.decode('utf-8', errors='ignore')
    
    return str(value)

def fetch_all_emails(pop3_server, pop3_port, username, password):
    """
    获取收件箱中所有邮件并正确解析。
    - 修正了邮件重复添加的逻辑错误。
    - 修正了邮件正文的解析逻辑。
    - 增加了对 payload 为 None 的检查，防止崩溃。
    """
    server = None 
    try:
        print("正在连接到邮件服务器...")
        context = ssl.create_default_context()
        server = poplib.POP3_SSL(pop3_server, pop3_port, context=context)
        
        print("正在登录...")
        server.user(username)
        server.pass_(password)
        
        resp, mails, octets = server.list()
        if not mails:
            print("收件箱是空的。")
            return []

        print(f"收件箱中有 {len(mails)} 封邮件，开始处理...")
        email_contents = []
        for i in range(1, len(mails) + 1):
            try:
                resp, lines, octets = server.retr(i)
                msg = email.message_from_bytes(b'\r\n'.join(lines))
                
                subject = decode_str(msg.get('Subject', 'No Subject'))
                sender = decode_str(msg.get('From', 'No Sender'))
                
                body = ""
                if msg.is_multipart():
                    for part in msg.walk():
                        content_type = part.get_content_type()
                        if "text/plain" in content_type:
                            payload = part.get_payload(decode=True)
                            if payload: 
                                charset = part.get_content_charset() or 'utf-8'
                                body = payload.decode(charset, errors='ignore')
                            break 
                else: 
                    payload = msg.get_payload(decode=True)
                    if payload: 
                        charset = msg.get_content_charset() or 'utf-8'
                        body = payload.decode(charset, errors='ignore')

                email_contents.append({
                    "from": sender,
                    "subject": subject,
                    "body": body.strip() 
                })
                print(f"成功处理第 {i} 封邮件: {subject}")

            except Exception as e:
                print(f"处理第 {i} 封邮件时出错: {e}")
        
        return email_contents

    except poplib.error_proto as e:
        print(f"POP3 协议错误: {e}")
        return []
    except Exception as e:
        print(f"连接或登录时发生错误: {e}")
        return []
    finally:
        if server and server.sock: 
            server.quit()
            print("已断开与邮件服务器的连接。")