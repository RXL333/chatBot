from dotenv import load_dotenv
import os
import requests

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

class ChatBot:
    def __init__(self, api_key, model="stepfun/step-3.5-flash:free"):
        self.api_key = api_key
        self.model = model
        self.url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        self.messages = []
        self.total_tokens = 0
    
    def chat(self, user_input, system_prompt="你是一个有帮助的AI助手"):
        # 设置系统提示
        if not self.messages:
            self.messages.append({"role": "system", "content": system_prompt})
        
        # 添加用户消息
        self.messages.append({"role": "user", "content": user_input})
        
        # 发送请求
        data = {
            "model": self.model,
            "messages": self.messages,
            "temperature": 0.7,
            "max_tokens": 2000
        }
        
        try:
            response = requests.post(self.url, headers=self.headers, json=data)
            print(f"\n🔍 调试信息：")
            print(f"状态码：{response.status_code}")
            print(f"返回内容：{response.text}")  # 打印原始返回内容
            print("=" * 50)
            
            result = response.json()
            
            # 检查是否有错误
            if 'error' in result:
                print(f"❌ API错误：{result['error']}")
                return None, None
            
            # 检查是否有choices
            if 'choices' not in result:
                print("❌ 返回数据格式异常，没有choices字段")
                print(f"完整返回：{result}")
                return None, None
            
            # 提取回复
            reply = result['choices'][0]['message']['content']
            self.messages.append({"role": "assistant", "content": reply})
            
            # 统计token使用
            self.total_tokens += result['usage']['total_tokens']
            
            return reply, result['usage']
            
        except Exception as e:
            print(f"❌ 发生错误：{e}")
            return None, None
            # 设置系统提示
            if not self.messages:
                self.messages.append({"role": "system", "content": system_prompt})
            
            # 添加用户消息
            self.messages.append({"role": "user", "content": user_input})
            
            # 发送请求
            data = {
                "model": self.model,
                "messages": self.messages,
                "temperature": 0.7,
                "max_tokens": 2000
            }
            
            response = requests.post(self.url, headers=self.headers, json=data)
            result = response.json()
            
            # 提取回复
            reply = result['choices'][0]['message']['content']
            self.messages.append({"role": "assistant", "content": reply})
            
            # 统计token使用
            self.total_tokens += result['usage']['total_tokens']
            
            return reply, result['usage']
        
    def clear_history(self):
        self.messages = []
    
    def show_usage(self):
        print(f"\n累计使用tokens：{self.total_tokens}")

# 使用
if __name__ == "__main__":
    bot = ChatBot(API_KEY)
    
    print("🤖 AI聊天机器人（输入'清空'清空历史，'退出'结束）")
    print("=" * 50)
    
    while True:
        user_input = input("\n你：")
        
        if user_input.lower() in ['退出', 'exit', 'quit']:
            bot.show_usage()
            print("👋 再见！")
            break
        
        if user_input.lower() in ['清空', 'clear']:
            bot.clear_history()
            print("🗑️ 对话历史已清空")
            continue
        
        reply, usage = bot.chat(user_input)
        print(f"\nAI：{reply}")
        print(f"\n[本次使用 {usage['total_tokens']} tokens]")