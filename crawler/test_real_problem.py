#!/usr/bin/env python3
"""
测试真实题目页面结构
"""

import requests
from bs4 import BeautifulSoup

def test_problem_page():
    """测试题目页面"""
    url = "https://www.luogu.com.cn/problem/P1000"
    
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
        with open('test_problem_page.html', 'w', encoding='utf-8') as f:
            f.write(response.text)
        
        # 解析页面
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 查找标题
        title_elem = soup.find('h1', class_='lfe-h1')
        if title_elem:
            print(f"标题: {title_elem.get_text().strip()}")
        else:
            print("未找到标题")
        
        # 查找内容
        content_elem = soup.find('div', class_='am-article-bd')
        if content_elem:
            print(f"内容长度: {len(content_elem.get_text().strip())}")
            print(f"内容前100字符: {content_elem.get_text().strip()[:100]}")
        else:
            print("未找到内容 (am-article-bd)")
        
        # 尝试其他内容选择器
        content_elem2 = soup.find('div', class_='article-content')
        if content_elem2:
            print(f"内容2长度: {len(content_elem2.get_text().strip())}")
            print(f"内容2前100字符: {content_elem2.get_text().strip()[:100]}")
        else:
            print("未找到内容 (article-content)")
        
        # 查找难度
        difficulty_elem = soup.find('span', class_='am-badge')
        if difficulty_elem:
            print(f"难度: {difficulty_elem.get_text().strip()}")
        else:
            print("未找到难度")
        
        # 查找所有可能的标签
        all_badges = soup.find_all('a', class_='am-badge')
        print(f"找到 {len(all_badges)} 个标签:")
        for badge in all_badges:
            print(f"  - {badge.get_text().strip()}")
        
        # 查找页面中的所有div
        all_divs = soup.find_all('div', class_=True)
        print(f"\n找到 {len(all_divs)} 个带class的div:")
        for div in all_divs[:10]:  # 只显示前10个
            print(f"  - {div.name}.{div.get('class', [])}")
        
        print(f"\n页面已保存到: test_problem_page.html")
        
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    test_problem_page()
