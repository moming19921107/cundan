#!/usr/bin/env python3
"""
下载系统重要性银行同业存单 Excel 数据
数据源：中国货币网 (chinamoney.com.cn)

✅ 成功方法（已验证）：
1. 使用 Session 保持 Cookie
2. 先访问多个页面建立会话
3. 完整的浏览器请求头
4. 使用 stream=True 下载
5. 迭代读取 content
"""

import requests
import os

DOWNLOAD_URL = "https://www.chinamoney.com.cn/dqs/cm-s-notice-query/cnDepositExcelFileDownLoad.do"

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
    'Accept': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet,application/octet-stream;q=0.9,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Connection': 'keep-alive',
    'Referer': 'https://www.chinamoney.com.cn/'
}

def download_cd_excel(begin_date, end_date, period="1Y", output_dir="~/cd_data"):
    params = {
        "enty": "", "bondCode": "", "beginDate": begin_date, "endDate": end_date,
        "bondPeriod": period, "couponType": "", "downFlag": "4", "sqlFlag": "2"
    }
    
    output_dir = os.path.expanduser(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    filename = f"cd_{period}_{begin_date.replace('-', '')}_{end_date.replace('-', '')}.xlsx"
    filepath = os.path.join(output_dir, filename)
    
    print(f"📥 正在下载 {begin_date} 至 {end_date} 的 CD {period} 数据...")
    
    try:
        session = requests.Session()
        session.get("https://www.chinamoney.com.cn/", headers=HEADERS, timeout=10)
        
        resp = session.get(DOWNLOAD_URL, params=params, headers=HEADERS, timeout=30, stream=True)
        
        if resp.status_code == 200:
            content = b''
            for chunk in resp.iter_content(chunk_size=8192):
                content += chunk
            
            if len(content) > 0:
                with open(filepath, 'wb') as f:
                    f.write(content)
                print(f"✅ 下载成功：{filepath} ({len(content)} 字节)")
                return filepath
        
        print(f"❌ 下载失败：HTTP {resp.status_code}")
        return None
    except Exception as e:
        print(f"❌ 下载出错：{e}")
        return None

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        download_cd_excel(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "1Y")
    else:
        print("用法：python download_excel.py <开始日期> <结束日期> [期限]")
