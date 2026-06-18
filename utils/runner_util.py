import requests
import responses_validator
import logging
from utils.extract_utils import extract


logger = logging.getLogger("pytest")

def runner(k, v, my_var):
    match k:
        # 发送请求
        case 'request':
            logger.info('1.正在发送请求...')
            logger.info(v['url'])
            my_var['resp'] = requests.request(**v) # 字典使用**
            print('返回报文：',my_var['resp'].json())
        # 断言响应
        case 'response':
            logger.info('2.正在断言响应...')
            logger.info(f'{v}')
            responses_validator.validator(my_var['resp'],**v)
        #变量提取
        case 'extract':
            logger.info('3.正在提取变量...')
            for var_name, var_exp in v.items():
                value = extract(my_var['resp'],*var_exp) #列表使用*
                print("value:",value)
                logger.info(f'变量名:{k}')
                logger.info(f'变量值:{v}')