import matplotlib.pyplot as plt
import requests

url = "http://localhost:8000/scores.json" #uses local host
response = requests.get(url,timeout=15)
students = response.json()
names = [s["name"] for s in students]
scores = [s["score"] for s in students]
avg = sum(scores)/len(students)
print("Average Score:",avg)
plt.bar(names, scores)
plt.show()
