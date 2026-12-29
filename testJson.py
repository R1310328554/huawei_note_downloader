#coding=utf8

import json
import ast  # 引入 ast 模块
import requests,json,html
from lxml import etree


onenote = r'''
{'needSync': 0, 'rspInfo': {'attachments': [], 'data': '{"content":{"html_content":"\\u003cnote\\u003e\\u003celement type\\u003d\\"Text\\"\\u003e\\u003chw_font size \\u003d\\"1.0\\"\\u003e\\u0026#22914;\\u0026#26524;\\u0026#37096;\\u0026#32626;\\u0026#26576;\\u0026#26381;\\u0026#21153;\\u0026#21363;\\u0026#20351;\\u0026#24456;\\u0026#21385;\\u0026#23475;\\u0026#20294;\\u0026#26159;\\u0026#22914;\\u0026#26524;\\u003c/hw_font\\u003e\\u003c/element\\u003e\\u003celement type\\u003d\\"Text\\"\\u003e\\u0026#22914;\\u0026#26524;\\u0026#37096;\\u0026#32626;\\u0026#26576;\\u0026#26381;\\u0026#21153;\\u0026#21363;\\u0026#20351;\\u0026#24456;\\u0026#21385;\\u0026#23475;\\u0026#20294;\\u0026#26159;\\u0026#22914;\\u0026#26524;\\u0026#27809;\\u0026#20154;\\u0026#29992;\\u0026#65292;\\u0026#21363;\\u0026#20351;\\u0026#21333;\\u0026#27425;\\u0026#20351;\\u0026#29992;\\u0026#24456;\\u0026#23454;\\u0026#24800;\\u0026#65292;\\u0026#37027;\\u0026#20040;\\u0026#22240;\\u0026#20026;\\u0026#22266;\\u0026#23450;\\u0026#25104;\\u0026#26412;\\u0026#39640;\\u0026#65292;\\u0026#25152;\\u0026#20197;\\u0026#24635;\\u0026#20307;\\u0026#20063;\\u0026#26159;\\u0026#32508;\\u0026#21512;\\u0026#25104;\\u0026#26412;\\u0026#39640;\\u0026#65292;\\u003c/element\\u003e\\u003c/note\\u003e","content":"Text|如果部署某服务即使很厉害但是如果\\u003c\\u003e\\u003e\\u003c\\u003e\\u003c\\u003c\\u003cText|如果部署某服务即使很厉害但是如果没testtttt，","created":1738896480368,"delete_flag":0,"favorite":0,"first_attach_name":"","fold_id":1,"has_attachment":0,"has_todo":0,"is_lunar":0,"mContentType":0,"modified":1738896480336,"need_reminded":0,"prefix_uuid":"45ced1d4$1b23$4550$b656$597595d2e9d7","tag_id":"03141cec$4dc2$4fc7$b312$b7f83bf79db3","title":"如果部署某服务即使很厉害但是如果\\n如果部署某服务即使很厉害但是如果没testtttt，\\n","data3":"","data5":"{\\"data1\\":\\"如果部署某服务即使很厉害但是如果\\",\\"data2\\":\\"edit\\",\\"data4\\":\\"1\\",\\"data6\\":\\"14.0.14.300\\",\\"data8\\":\\"1\\"}","version":"28"}}', 'etag': '1', 'expireTime': 0, 'guid': 'FvxHPEo4aL8hVJzklW6REErZ8Rdycmi_I', 'kind': 'newnote', 'luid': '', 'noteEtag': '', 'noteGuid': '', 'recycleTime': 0, 'simpleNote': '', 'status': 2, 'uuid': ''}, 'Result': {'code': '0', 'desc': 'success'}}
'''



# 使用 py中 json 库， 来解析返回数据 
def test(): 
        global onenote # 注意， 这里是 单引号的json， py中json 库无法解析， 需要改成 双引号 ！
        onenote = onenote.replace("'", '"')  # 将单引号替换为双引号 ; 仍然是不行的: py314\Lib\json\decoder.py", line 361, in raw_decode --- obj, end = self.scan_once(s, idx)  ---- json.decoder.JSONDecodeError: Expecting ',' delimiter: line 3 column 20 (char 22)
        onenote = r'''
{
        "data": "{\"created\":1681708041341,\"data3\":\"\",\"data5\":\"{\\\"data1\\\":\\\"闲置\\\",\\\"data2\\\":\\\"edit\\\",\\\"data4\\\":\\\"1\\\",\\\"data6\\\":\\\"13.0.12.300\\\",\\\"data8\\\":\\\"1\\\"}\",\"delete_flag\":0,\"favorite\":0,\"first_attach_name\":\"\",\"fold_id\":4,\"has_attachment\":0,\"has_todo\":0,\"is_lunar\":0,\"modified\":1681708053701,\"need_reminded\":0,\"tag_id\":\"3d2ec7d5$c4ae$40bd$a9e2$abe3de3f6b10\",\"title\":\"闲置\\n同事之间，邻居之间，小区之间 共享 闲置\\n\",\"version\":\"28\",\"uuid\":\"0ac9b36e$1470$4d07$8cfb$721f236306b3\",\"guid\":\"FrRwzKRZQv_gQstxZLhdNjqRxuecE0L_4\"}",
        "etag": "3",
        "expireTime": 0,
        "guid": "FrRwzKRZQv_gQstxZLhdNjqRxuecE0L_4",
        "kind": "newnote",
        "luid": "",
        "modified": 0,
        "recycleTime": 0,
        "status": 2,
        "uuid": "0ac9b36e$1470$4d07$8cfb$721f236306b3"
    }
    '''
        # 最后面 不要画蛇添足： }, 是不行的， 需要是 }， 必须符合json规范！否则： json.decoder.JSONDecodeError: Extra data: line 13 column 6 (char 874) 

        
        
        onenote = r'''
{
    "needSync": 0,
    "rspInfo": {
        "attachments": [],
        "data": "{\"content\":{\"html_content\":\"\\u003cnote\\u003e\\u003celement type\\u003d\\\"Text\\\"\\u003e\\u003chw_font size \\u003d\\\"1.0\\\"\\u003e\\u0026#23427;\\u0026#24377;\\u0026#22238;\\u0026#30340;\\u0026#19968;\\u0026#30636;\\u0026#38388;\\u0026#31435;\\u0026#21363;\\u0026#20570;\\u0026#21028;\\u0026#26029;\\u0026#28982;\\u0026#21518;\\u0026#19981;\\u0026#24908;\\u003c/hw_font\\u003e\\u003c/element\\u003e\\u003celement type\\u003d\\\"Text\\\"\\u003e\\u0026#23427;\\u0026#24377;\\u0026#22238;\\u0026#30340;\\u0026#19968;\\u0026#30636;\\u0026#38388;\\u0026#31435;\\u0026#21363;\\u0026#20570;\\u0026#21028;\\u0026#26029;\\u0026#28982;\\u0026#21518;\\u0026#19981;\\u0026#24908;\\u0026#19981;\\u0026#24537;\\u0026#30340;\\u0026#22238;\\u0026#24212;\\u0026#23427;\\u0026#65281; \\u0026#23601;\\u0026#26159;\\u0026#35828;\\u0026#65292;\\u0026#24320;\\u0026#22987;\\u0026#30340;\\u0026#26102;\\u0026#20505;\\u0026#65292;\\u0026#21453;\\u0026#24212;\\u0026#35201;\\u0026#24555;\\u0026#65281;\\u003cbr\\u003e\\n\\u0026#25112;\\u0026#30053;\\u0026#19978;\\u0026#34256;\\u0026#35270;\\u0026#23427;\\u0026#25112;\\u0026#26415;\\u0026#19978;\\u0026#37325;\\u0026#35270;\\u0026#23427;\\u0026#12290;\\u0026#12290;\\u003c/element\\u003e\\u003c/note\\u003e\",\"content\":\"Text|它弹回的一瞬间立即做判断然后不慌\\u003c\\u003e\\u003e\\u003c\\u003e\\u003c\\u003c\\u003cText|它弹回的一瞬间立即做判断然后不慌不忙的回应它！ 就是说，开始的时候，反应要快！\\n战略上藐视它战术上重视它。。\",\"created\":1773233237695,\"delete_flag\":0,\"favorite\":0,\"first_attach_name\":\"\",\"fold_id\":1,\"has_attachment\":0,\"has_todo\":0,\"is_lunar\":0,\"mContentType\":0,\"modified\":1773233255088,\"need_reminded\":0,\"prefix_uuid\":\"df27b77d$a47d$42a3$b7c8$f45dc0066a36\",\"tag_id\":\"03141cec$4dc2$4fc7$b312$b7f83bf79db3\",\"title\":\"它弹回的一瞬间立即做判断然后不慌\\n它弹回的一瞬间立即做判断然后不慌不忙的回应它！ 就是说，开始的时候，反应要快！\\n战略上藐视它战术上重视它。。\\n\",\"unstruct_uuid\":\"Fh_AvNbFOKP5EqA-zL3JCLo6dpfujzij-\",\"data3\":\"\",\"data5\":\"{\\\"data1\\\":\\\"它弹回的一瞬间立即做判断然后不慌\\\",\\\"data2\\\":\\\"edit\\\",\\\"data4\\\":\\\"1\\\",\\\"data6\\\":\\\"14.0.26.300\\\",\\\"data8\\\":\\\"1\\\"}\",\"version\":\"28\"}}",
        "etag": "2",
        "expireTime": 0,
        "guid": "Fh_AvNbFOKP5EqA-zL3JCLo6dpfujzij-",
        "kind": "newnote",
        "luid": "",
        "noteEtag": "",
        "noteGuid": "",
        "recycleTime": 0,
        "simpleNote": "",
        "status": 2,
        "uuid": ""
    },
    "Result": {
        "code": "0",
        "desc": "success"
    }
}
        '''

        contentData = json.loads(onenote)
        # print(contentData)
        t = contentData.get('rspInfo').get('data')
        content_string = json.loads(t).get('content').get('html_content')
        title = json.loads(t).get('content').get('title')
        data5_str = json.loads(t).get('content').get('data5')
        # data5_str = content_dict.get('data5')
        # 5. 解析 data5 字符串，最终获取 data1
        if data5_str:
            data5_dict = json.loads(data5_str)
            data1 = data5_dict.get('data1')
            print(f"成功获取 data1: {data1}")
        else:
            print("未找到 data5 字段")
        
        #
        imgList = json.loads(t).get('fileList')
        if imgList != None and len(imgList) > 0:
            imgpos = 0
            while content_string.find('图片')!=-1:
                content_string.replace('图片',imgList[imgpos].get('name'),1)
                imgpos+=1
                
        t = html.unescape(content_string)
        html1=etree.HTML(t)
        result = html1.xpath('string(.)')
        print(result)
        
        # title = html1.xpath('title')
        print('==================================')
        print(title)



# 使用 ast 来解析返回数据 
def test1():
    # 1. 使用 ast.literal_eval 解析最外层的单引号字典字符串
    json_data = ast.literal_eval(onenote)
    print("解析最外层成功")

    # 2. 提取 data 字段，注意这里的数据结构变成了 json_data['rspInfo']['data']
    inner_data_str = json_data['rspInfo']['data']

    # 3. 内部的 data 是标准的双引号 JSON 字符串，继续使用 json.loads 解析
    json_data_data = json.loads(inner_data_str)
    print("解析内层 data 成功")

    # 4. 提取你需要的字段
    created = json_data_data['content'].get('created')
    # 注意：根据你提供的数据结构，guid 和 has_attachment 在更外层或 content 内部
    # 这里假设你要取的是 rspInfo 里的 guid 和 content 里的 has_attachment
    rsp_guid = json_data['rspInfo'].get('guid')
    has_attachment = json_data_data['content'].get('has_attachment')
    title = json_data_data['content'].get('title')
    content = json_data_data['content'].get('content')

    print(f"created: {created}")
    print(f"rsp_guid: {rsp_guid}")
    print(f"has_attachment: {has_attachment}")
    print(f"title: {title}")
    print(f"content: {content}")



test()