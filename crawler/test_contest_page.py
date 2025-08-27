#!/usr/bin/env python3
"""
测试具体比赛页面结构
"""

import requests
import json
import re
from urllib.parse import unquote

def test_contest_page():
    """测试比赛页面"""
    contest_id = "1030"  # CSP 2019 入门级第一轮
    url = f"https://ti.luogu.com.cn/problemset/{contest_id}"
    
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
        with open('contest_page.html', 'w', encoding='utf-8') as f:
            f.write(response.text)
        
        # 查找嵌入的JSON数据
        json_match = re.search(r'window\._feInjection\s*=\s*JSON\.parse\(decodeURIComponent\("([^"]+)"\)\)', response.text)
        
        if json_match:
            json_str = unquote(json_match.group(1))
            data = json.loads(json_str)
            
            print(f"\nJSON数据结构:")
            print(f"Keys: {list(data.keys())}")
            
            if 'currentData' in data:
                current_data = data['currentData']
                print(f"currentData keys: {list(current_data.keys())}")
                
                if 'problems' in current_data:
                    problems = current_data['problems']
                    print(f"problems keys: {list(problems.keys())}")
                    
                    if 'result' in problems:
                        problem_list = problems['result']
                        print(f"找到 {len(problem_list)} 个题目")
                        
                        if problem_list:
                            print(f"\n第一个题目示例:")
                            first_problem = problem_list[0]
                            print(f"Keys: {list(first_problem.keys())}")
                            print(f"Title: {first_problem.get('title', 'N/A')}")
                            print(f"Content: {first_problem.get('content', 'N/A')[:100]}...")
                            print(f"Options: {first_problem.get('options', [])}")
                            print(f"Answer: {first_problem.get('answer', 'N/A')}")
                        else:
                            print("题目列表为空")
                    else:
                        print("没有找到problems.result")
                else:
                    print("没有找到problems")
            else:
                print("没有找到currentData")
        else:
            print("没有找到JSON数据")
        
        print(f"\n页面已保存到: contest_page.html")
        
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    test_contest_page()
