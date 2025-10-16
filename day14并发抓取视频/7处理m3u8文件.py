'''
#EXTINF:3.96,
yweVBLTW.ts
#EXTINF:2,
mol3juCk.ts
#EXTINF:2,
STSxVMI0.ts

#EXTINF:3.96,
0.ts
#EXTINF:2,
1.ts
#EXTINF:2,
2.ts
'''
def do_m3u8():
    '''
    将我们的m3u8文件中的ts文件 和下载后的名称进行一一对应
    :return:
    '''
    with open('index.m3u8', 'r', encoding='UTF-8') as f:
        data = f.readlines()
    f = open('ts/index.m3u8', 'w', encoding='UTF-8')
    i = 0
    for line in data:
        # 跳过# 号开头的注释
        if line.startswith('#'):
            f.write(line)
        else:
            f.write(str(i)+'.ts'+'\n')
            i += 1

if __name__ == '__main__':
    do_m3u8()