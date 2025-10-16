import urllib.request

url = 'https://www.baidu.com/s?ie=utf-8&f=8&rsv_bp=1&rsv_idx=1&tn=baidu&wd=%E6%9D%9C%E5%8D%A1%E8%BF%AA&fenlei=256&rsv_pq=0xc3e6c17800092a97&rsv_t=b943aXFJg91J%2FYd2pUe1N7Sed6MBjVYPE%2Bpi%2FaAIVXUg2OW0s%2F%2BeFR%2Bh2G3%2B&rqlang=en&rsv_enter=1&rsv_dl=tb&rsv_sug3=11&rsv_sug1=11&rsv_sug7=101&rsv_sug2=0&rsv_btype=i&prefixsug=%25E6%259D%259C%25E5%258D%25A1%25E8%25BF%25AA&rsp=5&inputT=6355&rsv_sug4=6596&rsv_sug=1'

print(urllib.request.unquote(url))