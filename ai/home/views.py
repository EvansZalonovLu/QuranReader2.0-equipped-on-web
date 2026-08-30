from django.shortcuts import render
from django.contrib import messages
import streamlit as st
import os
from openai import OpenAI
client = OpenAI(
    api_key="sk-1dd*****************************",  
    base_url="https://api.deepseek.com")
FILE_PATH = os.path.join(os.path.dirname(__file__), 'quran.txt')#"quran.txt" 

#open fike to read
def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def search_keywords(question, content):
    # split sentences by 。
    sentences = content.split('。')  
    
    #search
    matched = []
    for sentence in sentences:
        
        for word in question:
            if word in sentence:
                matched.append(sentence)
                break
    
    return matched


def ask_deepseek(question, context):
    
    prompt = f"""
请根据以下资料回答问题：

【资料】
{context}

【问题】
{question}

【要求】
- 据资料回答，按照伊斯兰教的价值观和思维方式，对经文做出解释，关联经文与问题
- 纯文本回答，不要用任何标记符号
- 不要用 ##、***、--- 等任何格式符号，更不要用表格
- 不要用 Markdown 格式
- 直接输出纯文字内容
"""

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "详细的回答问题"},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
#adjust by the form from authority
#goharuniek
def main(h):
    
    content = read_file(FILE_PATH)#read file actually
    
    while True:
        question = h
        if question in ['退出', 'exit', 'quit']:
            break
        
        #search
        
        context = search_keywords(question, content)
        #it must base on the quran related things
        if not context:
            
            continue
        
        # answer
        answer = ask_deepseek(question, "\n".join(context))
        return answer
#ooooooooooo


def interact(request):
    if request.method == 'POST':
        user_input = request.POST.get('user_input')
        if user_input:
            result = main(user_input)
            messages.success(request, result)
    return render(request, 'home.html')
