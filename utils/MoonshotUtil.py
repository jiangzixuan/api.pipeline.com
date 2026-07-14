from openai import OpenAI
from fastapi.responses import StreamingResponse

'''
用openai调用月之暗面kimi模型
'''

client = OpenAI(
    api_key = "sk-tAQGVFERrTR8hDa95cDSPMqiWT0tP91w1CQjecAehtwGLy99",
    base_url = "https://api.moonshot.cn/v1",
)
 
class MoonshotUtil:
    def __init__(self):
        self.API_KEY = "sk-tAQGVFERrTR8hDa95cDSPMqiWT0tP91w1CQjecAehtwGLy99"
        self.base_url = "https://api.moonshot.cn/v1"
    
    def CallKimi(self, messages:str, stream: bool, model:str = "kimi-k2-0905-preview"):

        response = client.chat.completions.create(
        model = model,
        messages = messages,
        temperature = 0.7,
        stream=stream
        )

        if(stream):
            collected_messages = []
            for idx,chunk in enumerate(response):
                # print("Chunk received, value: ", chunk)
                try:
                    chunk_message = chunk.choices[0].delta
                except:
                    print("解析JSON时出错，跳过该行")
                    continue  # 忽略解析错误
            
                if not chunk_message.content:
                    continue
                else:
                    #print(chunk_message.content)
                    yield chunk_message.content
                #collected_messages.append(chunk_message)  # save the message
                #print(f"#{idx}: {''.join([m.content for m in collected_messages])}")
                
        else:
            return response.choices[0].message.content

