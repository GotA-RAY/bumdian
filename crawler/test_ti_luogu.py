#!/usr/bin/env python3
"""
测试洛谷有题网站结构
"""

import requests
from bs4 import BeautifulSoup
import re

def test_ti_luogu():
    """测试洛谷有题网站"""
    url = "https://ti.luogu.com.cn/problemset/"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        
        print(f"状态码: {response.status_code}")
        print(f"内容长度: {len(response.text)}")
        
        # 保存页面内容
        with open('ti_luogu_page.html', 'w', encoding='utf-8') as f:
            f.write(response.text)
        
        # 解析页面
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 查找所有链接
        all_links = soup.find_all('a', href=True)
        print(f"找到 {len(all_links)} 个链接")
        
        # 查找可能的题目链接
        problem_links = []
        for link in all_links:
            href = link['href']
            if '/problem/' in href or '/p/' in href or 'problem' in href:
                problem_links.append(link)
                print(f"题目链接: {href} - {link.get_text().strip()}")
        
        print(f"\n找到 {len(problem_links)} 个可能的题目链接")
        
        # 查找所有div
        all_divs = soup.find_all('div', class_=True)
        print(f"\n找到 {len(all_divs)} 个带class的div:")
        for div in all_divs[:20]:  # 只显示前20个
            print(f"  - {div.name}.{div.get('class', [])}")
        
        # 查找所有script标签
        scripts = soup.find_all('script')
        print(f"\n找到 {len(scripts)} 个script标签")
        
        # 查找包含数据的script
        for i, script in enumerate(scripts):
            if script.string and ('window' in script.string or 'data' in script.string):
                print(f"Script {i}: 包含数据")
                print(f"  内容前200字符: {script.string[:200]}")
        
        # 查找所有可能的题目容器
        problem_containers = soup.find_all(['div', 'section'], class_=re.compile(r'problem|question|item'))
        print(f"\n找到 {len(problem_containers)} 个可能的题目容器")
        
        print(f"\n页面已保存到: ti_luogu_page.html")
        
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    test_ti_luogu()
