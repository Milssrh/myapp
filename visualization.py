import matplotlib.pyplot as plt
import seaborn as sns

endpoints = ['GET /', 'GET /test', 'POST /data']
requests_count = [150, 75, 120]

sns.set_style("whitegrid")
plt.figure(figsize=(8, 5))
sns.barplot(x=endpoints, y=requests_count, palette="Blues_d")

plt.title('Статистика запросов к API', fontsize=14, fontweight='bold')
plt.xlabel('Endpoint', fontsize=12)
plt.ylabel('Количество запросов', fontsize=12)

for i, v in enumerate(requests_count):
    plt.text(i, v + 3, str(v), ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('requests_stats.png', dpi=150)
plt.show()

print("График сохранён как 'requests_stats.png'")