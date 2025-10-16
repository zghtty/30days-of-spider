import requests
# https://xueqiu.com/


headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36',
    'Cookie': 'acw_tc=2760826316754295707436141e162f02fb5d001aeb64057b3fe48107be4bf2; xq_a_token=06c970814873215375f1cd02e4c8e64b740f6704; xqat=06c970814873215375f1cd02e4c8e64b740f6704; xq_r_token=9546eea976a2e2f78e2667bb2221518d5306c5b6; xq_id_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJ1aWQiOi0xLCJpc3MiOiJ1YyIsImV4cCI6MTY3NzM3MDg0NiwiY3RtIjoxNjc1NDI5NTU3NDI1LCJjaWQiOiJkOWQwbjRBWnVwIn0.S7rEyMF7lDUABg8eZwBfXCZ8t2fUsN3FeIij3ztt29uxuSwUomQfR1isI_DFT3VS0Cf4fcvxt4xW-B8-TBRzTiR3B3b6B3AJ5BFVY1uNG2FJF5H3zKelahWl5HJEKmCUBkXHuS_tCoH2RpGELl0ihXBdj3mCr9uQnRDLqvH2P4waXD3QtkT7FMBKghYy4IMB7yFdDWyshOADcOMtbZDCXirdN3foSTdSnm_pOUDrApRCDoIGLCMan5i3jI4UVzgffiaV4E-yLYGdyYP36P0X2soKp7bbPv-mD2-nroRJGuy_ZmqljTIFXo1EqV_woUM50VRmBD269IMnsXiPPLWmrA; u=241675429570752; device_id=d9010b12ffd46b818f8cee1e648bc21f; Hm_lvt_1db88642e346389874251b5a1eded6e3=1675429577; Hm_lpvt_1db88642e346389874251b5a1eded6e3=1675429729'
}
url = 'https://xueqiu.com/statuses/hot/listV2.json?since_id=-1&max_id=448676&size=15'
res = requests.get(url, headers=headers)
# print(res.json())
print(res.content.decode())