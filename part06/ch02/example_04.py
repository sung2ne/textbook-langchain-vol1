# JSONPlaceholder (테스트용)
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print(response.json())

# 공휴일 API (Nager.Date v4: /api/v4/Holidays/{국가 코드}/{연도})
response = requests.get("https://nagerholidays.com/api/v4/Holidays/KR/2026")
holidays = response.json()
for h in holidays[:3]:
    print(f"{h['date']}: {h['name']}")
