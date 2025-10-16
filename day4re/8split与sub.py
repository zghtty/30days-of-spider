import re

# split 拆分
# print(re.split('\d' ,'abc1defg2qwe'))
# print(re.split('\s' ,'abc\rdefg\nqwe'))

# sub  正则替换
# print(re.sub('\s' , '','abc\rdefg\nq' 'we'))
print(repr(re.sub('[a-z]' , '------','abc\rdefg\nq' 'we')))