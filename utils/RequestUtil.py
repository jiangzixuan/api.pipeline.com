#导入requests包
import requests

"""
1、requests包调用http请求示例
2、实例方法和静态方法定义和调用示例
"""
class RequestUtil:

    #实例方法，需要被实例化后调用的方法，第一个参数必须是self
    def httpGet(self, url):
        req = requests.get(url)
        return "httpGet:" + str(req.status_code)

    #实例方法，如果不需要被实例化后调用，第一个参数也可以不是self
    #建议使用静态方法
    def httpStaticGet(url):
        req = requests.get(url)
        return "httpGet2:" + str(req.status_code)

    #静态方法，第一个参数不是self
    @staticmethod
    def httpPost(url):
        req = requests.get(url)
        return req.text[:100] + "..."

    
if __name__ == "__main__":
    url = "https://www.runoob.com/"
    req = RequestUtil()
    #通过实例化类去访问的方法，其方法的第一个参数必须是self
    print(req.httpGet(url))

    #不通过实例化类去访问的方法，其方法的第一个参数不必须是self
    print(RequestUtil.httpGet2(url))

    print(RequestUtil.httpPost(url))