import requests
import json

"""
1、用request原生调用 DeepSeek API 获取响应
2、下划线用法说明
   __XX__ 双下划线前缀加后缀，一般都是特殊函数，如：__init__ 方法表示构造函数，在类初始化时会自动调用
   _ 单下划线开头的字段或者函数，一般表示该方法或属性是受保护的，在类被外部import后，这些方法或属性不应该被直接访问（只是命名规范，不是强制的）
   __双下划线开头的，用于名称改写，避免名称冲突
"""
class Deepseek_Util(): 
    #__init__方法，在类初始化时，会自动调用
    def __init__(self):
        self.API_KEY = "sk-401dbebc0180419bacb8a6cb10011d97"
        self.DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"
        self.headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.API_KEY}"
            }
        
    def Call_Deepseek(self, model, message, stream=False):
        """
        调用 DeepSeek API
        :param model: 模型名称
        :param message: 消息列表
        :param stream: 是否流式传输
        :return: None
        """
        url = self.DEEPSEEK_URL
        headers = self.headers

        data = {
            "model": model,  # 指定使用 R1 模型（deepseek-reasoner）或者 V3 模型（deepseek-chat）
            "messages": message,  # 消息列表（支持文本和图片）
            "stream": stream,  # 是否流式传输
            "temperature": 0.7,  # 温度参数，控制生成文本的随机性，默认为0代表输出非常确定。增加温度会使输出更随机和多样化
            "top_p": 1,  # top_p 参数，控制生成文本的多样性，默认为1代表使用所有可能的词
            "max_tokens": 4000,  # 最大生成 token 数量，默认为4000（识别题目可能需要更多token）
            "stop": None  # 停止生成的标记，默认为None
        }

        if stream: # 如果是流式传输
            response = requests.post(url, headers=headers, json=data, stream=True)

            for line in response.iter_lines():
                if not line:
                    continue  # 跳过空行
                
                # 处理SSE格式（去除"data: "前缀）
                line = line.decode("utf-8").lstrip("data: ").strip()
                if line == "[DONE]":  # 流式结束标记
                    break
                    
                try:
                    # 解析JSON获取内容
                    chunk = json.loads(line)
                    content = chunk["choices"][0]["delta"].get("content", "")
                    if content:
                        #print(content, end='', flush=True)  # 实时打印内容
                        yield content  # 生成内容片段
                except (json.JSONDecodeError, KeyError):
                    print("解析JSON时出错，跳过该行")
                    continue  # 忽略解析错误

                    #result = json.loads(decoded_line)
                    #print(result['choices'][0]['delta']['content'])
                    
        else: # 如果不是流式传输
            response = requests.post(url, headers=headers, json=data, stream=False)
            result = response.json()
            return result
        
if __name__ == "__main__":
    message = [
                {"role": "system", "content": "你是一个专业的助手"},
                {"role": "assistant", "content": "请用诙谐的风格回答"},
                {"role": "user", "content": "为什么我这么帅？"}
            ]

    dsUtil = Deepseek_Util()
    dsUtil.Call_Deepseek(model="deepseek-chat", message=message, stream=True)  # 调用函数并打印结果