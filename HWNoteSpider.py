#coding=utf8

import requests,json,html
from lxml import etree
import os, time

list_url = "https://cloud.huawei.com/notepad/simplenote/query" # 获取所有笔记的列表接口
content_url = "https://cloud.huawei.com/notepad/note/query"    # 获取单条笔记的明细接口
payload = json.dumps({
  "traceId": ""
})
header= {
  'Cookie': '修改这里',
  'Content-Type': 'application/json'
}


HuaweiMemoBaseDir = r"E:\HuaweiMemo" # 按需修改这里， 作为下载的华为笔记的存放目录
check_content = False # 是否检查内容， 如果为 True， 则会检查列表接口获取的内容是否和内容接口获取的内容一致， 如果不一致，则跳过写入文件。 如果为 False，则不检查内容，直接写入文件。
write_to_year_month_dir = True # 是否另外的按年月目录存放， 如果为 True，则会按年月目录存放， 如果为 False，则所有笔记都存放在 HuaweiMemoBaseDir 目录下，且仅有一个 HuaweiMemoAll.txt 文件，里面包含所有笔记的内容。  
handle_attachment = False # 是否处理附件， 如果为 True，则会把有附件的笔记单独存放在 has_attachment 目录下，且每个笔记单独一个目录，里面包含 note.txt 文件，里面包含笔记的内容。 如果为 False，则不处理附件，所有笔记都存放在 HuaweiMemoBaseDir 目录下。

HuaweiMemoListRaw = 'HuaweiMemoListRaw.json' # 华为笔记列表接口原始数据文件名
HuaweiMemoAll = 'HuaweiMemoAll.txt' # 华为笔记列表接口原始数据, 处理后的存放文件的文件名
write_title = True # 是否写入标题， 如果为 True，则会写入标题和内容， 如果为 False，则只写入内容。
write_created_time = True # 是否在合并文本中写入笔记创建时间。

#解析所有note目录json数据
def getAllNote():
    if not header.get('Cookie') or header.get('Cookie') == '修改这里':
        print("请在代码中修改 header 中的 Cookie 值为你自己的 Cookie 值。")
        exit(1)

    response = requests.request("POST", list_url, headers=header, data=payload)
    result = json.loads(response.text)
    result_json = result.get('rspInfo').get('noteList')
    return result_json


if __name__ == '__main__':
    # 如果 HuaweiMemoListRaw.json 文件存在，则读取文件内容，否则调用 getAllNote() 获取数据并写入文件
    result_json_file = os.path.join(HuaweiMemoBaseDir, HuaweiMemoListRaw)
    if os.path.exists(result_json_file):
        print(f"{HuaweiMemoListRaw} 文件存在，读取文件内容。")
        with open(result_json_file, "r", encoding="utf8") as f_json:
            result_json = json.load(f_json)
    else:
        result_json = getAllNote()
        print(f"获取到 {len(result_json)} 条 note 数据。")
    # print(result_json)

    # 写入到本地json文件 : HuaweiMemoListRaw.json
    with open(result_json_file, "w+", encoding="utf8") as f_json:
        json.dump(result_json, f_json, ensure_ascii=False, indent=4)


    dataFile = os.path.join(HuaweiMemoBaseDir, "HuaweiMemoAll.txt")
    f = open(dataFile,"w+",encoding="utf8")
    cnt = 0
    for j in result_json:
        cnt += 1
        # print(f"正在处理第 {cnt} 条 note 数据。")
        # print(f"{cnt}")
        # if cnt % 10 == 0:
        #     break
        # print(json.loads(json.dumps(j.get('data'))))
        if write_title:
            f.writelines('\n笔记标题: ')

        data = json.loads(j.get('data'))
        title = data.get('title')

        # f.writelines(json.loads(j.get('data')).get('title')+'\n内容:\n')
        created = data.get('created')
        # 将 created 时间戳解析为年月日时分秒， 并获取对应的年月 目录， 如果目录不存在，则创建目录
        created_time = time.localtime(created/1000)
        created_year_month = time.strftime("%Y-%m", created_time)

        # 创建目录
        month_dir = os.path.join(HuaweiMemoBaseDir, created_year_month)
        if not os.path.exists(month_dir):  
            os.makedirs(month_dir)

        # 将 title 拆分为两个变量， 第一行为变量 true_title， 第二行及以后内容为 变量 true_content， 都是字符串类型。
        true_title = title.split('\n')[0]
        if not true_title:
            # true_title = "无标题"
            print(f"note {title} 没有标题，使用默认标题: {true_title}")
            continue

        if write_title:
            f.writelines(true_title)
            
        if write_created_time:
            f.writelines(f'\n创建时间: {time.strftime("%Y-%m-%d %H-%M-%S", created_time)}\n')

        true_content = '\n'.join(title.split('\n')[1:])
        
        # 将 created + ___ +  true_title 第一行的作为文件名， 第二行及以后内容作为文件内容，写入 到对应的年月目录下的 note.txt 文件中
        note_file_path = os.path.join(month_dir, str(created) + "___" + true_title + ".txt")
        # 如果 note_file_path 文件已经存在，则跳过写入文件
        
        if write_to_year_month_dir and not os.path.exists(note_file_path):
            # print(f"note {true_title} 已经存在，跳过写入文件。")
            if true_content:
                # 如果 true_title 包含特殊字符不能作为文件名的话， 那么 把 true_title 中的特殊字符替换为下划线
                true_title_normalized = true_title.replace('\\', '_').replace('/', '_').replace(':', '_').replace('*', '_').replace('?', '_').replace('"', '_').replace('<', '_').replace('>', '_').replace('|', '_')  
                note_file_path = os.path.join(month_dir, str(created) + "___" + true_title_normalized + ".txt")
                if true_title_normalized != true_title:
                    print(f"note {true_title} 包含特殊字符，已替换为 {true_title_normalized} 作为文件名。")

                with open(note_file_path, "w+", encoding="utf8") as f_note:
                    f_note.writelines(true_content)
            else:
                print(f"note {true_title} 没有内容， 或没有标题，直接写全部数据到文件。")  # todo， 这里可能需要优化， 因为有些 note 可能没有内容， 但是有标题， 但是有些 note 可能没有标题， 但是有内容， 所以这里需要根据实际情况来判断。                
                with open(note_file_path, "w+", encoding="utf8") as f_note:
                    f_note.writelines(title)
        else:
            pass
            # print(f"note {true_title} 已经存在，跳过写入文件。")

        has_attachment = data.get('has_attachment')
        # 如果 has_attachment 为 1，则说明有附件， 则创建对应的附件目录， 并把当前 note 写入到那个目录
        if handle_attachment and has_attachment == 1:
            attachment_dir = os.path.join(HuaweiMemoBaseDir, "has_attachment", created_year_month, data.get('guid'))
            if not os.path.exists(attachment_dir):
                os.makedirs(attachment_dir)
            # 将当前 note 写入到附件目录下的 note.txt 文件中
            with open(os.path.join(attachment_dir, "note.txt"), "w+", encoding="utf8") as f_note:
                f_note.writelines('标题: \n')
                f_note.writelines(data.get('title')+'\n内容:\n')

        if not check_content:
            f.writelines('笔记内容：\n' + true_content + '\n\n')
            continue

        guid = data.get('guid')
        # print(guid)
        ##  request content
        contentPayload = json.dumps({
            "ctagNoteInfo": "",
            "ctagNoteTag2": "123", # 可以不要传递 ctagNoteTag 、 traceId， 所以这里加了2 区分下
            "guid": guid,
            "kind": "newnote",
            "startCursor": "44032",
            "traceId2": "123"
        })

        try:
            contentRes = requests.request("POST", content_url, headers=header, data=contentPayload)
            contentData = json.loads(contentRes.text)
            # print(contentData)
            rspInfo = contentData.get('rspInfo')
            if not rspInfo:
                print(f"有的文档的类型不是 newnote， 而是 note； 如：  {guid}")
                contentPayload = json.dumps({
                    "ctagNoteInfo": "",
                    "ctagNoteTag2": "123",
                    "guid": guid,
                    "kind": "note", 
                    "startCursor": "44032",
                    "traceId2": "123"
                })
                contentRes = requests.request("POST", content_url, headers=header, data=contentPayload)
                contentData = json.loads(contentRes.text)
                rspInfo = contentData.get('rspInfo')
            t = rspInfo.get('data')
            cc = json.loads(t).get('content')
            content_string = cc.get('html_content')
        except Exception as e:
            if contentData:
                print(f"note {true_title} 获取内容失败，跳过写入文件。请求返回： {contentData}; {guid}")
            # 打印具体错误
            # print(f"错误信息: {e}")
            print(f"发生错误 -> 类型: {type(e).__name__}, 详情: {str(e)}")
            # 休息 30 秒，防止被封 IP
            time.sleep(30)
            continue

        
        data5_str = json.loads(t).get('content').get('data5')
        # 5. 解析 data5 字符串，最终获取 data1
        data1 = ''
        if data5_str:
            data5_dict = json.loads(data5_str)
            data1 = data5_dict.get('data1')
            # print(f"成功获取 data1: {data1}")
        else:
            # print("未找到 data5 字段")
            data1 = None
        
        #
        imgList = json.loads(t).get('fileList')
        if imgList != None and len(imgList) > 0:
            imgpos = 0
            while content_string.find('图片')!=-1:
                content_string.replace('图片',imgList[imgpos].get('name'),1)
                imgpos+=1
                
        t = html.unescape(content_string)
        html1=etree.HTML(t)
        html_content = html1.xpath('string(.)') # todo， 这个方式可能有bug，但是先这样吧。
        # 如果 html_content 是以 data1 开头， 那么截去它。
        if data1:
            if html_content.startswith(data1):
                html_content = html_content[len(data1):].strip()
                if not data1 == true_title and not html_content == true_content:
                    print(f"{true_title} 标题或内容不一致，跳过写入文件。")
                    continue
        else:
            print(f"note ： {true_title} 的独立请求，返回数据中没有 data1, 即标题字段，跳过写入文件。")
            continue

        f.writelines('完整内容：\n' +html_content + '\n\n')

    f.close()
