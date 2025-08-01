import google.generativeai as genai

genai.configure(api_key="AIzaSyBbmgGTeWuQe4zd0aozPbuNamIHkNcFRgU")

model = genai.GenerativeModel("gemini-pro")

response = model.generate_content("파이썬으로 타자 연습 프로그램 만들어줘")
print(response.text)