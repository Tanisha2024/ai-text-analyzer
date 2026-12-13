import json
import requests
import os
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")
if not api_key:
    print("api key not found")
    exit()
headers={
    "Authorization":f"Bearer {api_key}",
    "Content-Type":"application/json"
}
print("api key loaded:",bool(api_key))
print("headers prepared successfully")
groq_url = "https://api.groq.com/openai/v1/chat/completions"
para=input('enter the para:')
print(para)
if para.strip() == "":
    print('please enter some text')
else:
    c=len(para)
    print(c)
    words=para.split()
    print(words)
    d=len(words)
    print(d)
    text_summary={
        "original_text":para,
        "character_count":c,
        "word_count":d 
}
    print(text_summary)
    prompt=f"""
    Summarise this paragraph in 3 bullet points.
    Identify its main topic.
    Extract 3 important keywords.
    Paragraph:
    {para}
    """
    print(prompt)
    print(type(prompt))
    payload={
        "model":"openai/gpt-oss-20b",
        "messages":[
            {
                "role":"system",
                "content":"you are a helpful text analyzer"
            },
            {
                "role":"user",
                "content":prompt
            }
        ]
    }
    try:
        response=requests.post(
            groq_url,
            headers=headers,
            json=payload,
            timeout=60
    )
        response.raise_for_status()
    except requests.exceptions.Timeout:
        print("request timed out.try again.")
    except requests.exceptions.HTTPError as error:
        print("API error:",error)
    except requests.exceptions.RequestException as error:
        print("request failed",error)
    print("status code:",response.status_code)
    response.raise_for_status()
    result=response.json()
    ai_answer=result['choices'][0]['message']['content']
    print('ai analysis:')
    print(ai_answer)
    with open('ai_analysis.txt','w',encoding='utf-8')as file:
        file.write(ai_answer)
    print(payload)
    print(type(payload))
    out=json.dumps(text_summary,indent=4)
    print(out)
    print(type(out))
    print(json.dumps(payload,indent=4))

    with open("text_summary.json","w")as file:
        file.write(out)
    with open("text_summary.json","r")as file:
        data=json.load(file)
        print(data)
        print(type(data))
