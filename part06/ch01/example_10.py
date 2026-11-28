import requests

robots = requests.get("https://news.ycombinator.com/robots.txt")
print(robots.text)
