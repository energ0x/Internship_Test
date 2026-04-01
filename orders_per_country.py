import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/orders_per_country_per_funnel.csv')
top_countries = df.groupby('order_country')['users_count'].sum().nlargest(10).index
df_top = df[df['order_country'].isin(top_countries)].copy()
pivot_df = df_top.pivot(index='quiz_funnel', columns='order_country', values='country_share_percent')
country_order = pivot_df.sum().sort_values(ascending=False).index
pivot_df = pivot_df[country_order]

sns.set_theme(style="whitegrid")
ax = pivot_df.plot(kind='bar', stacked=True, figsize=(18, 10), colormap='tab20c', width=0.7)

plt.title('Структура ТОП-10 країн покупців у кожній воронці (%)', fontsize=18, fontweight='bold', pad=20)
plt.ylabel('Частка від усіх покупців у воронці (%)', fontsize=14)
plt.xlabel('Назва воронки', fontsize=14)

plt.legend(title='Країна (Top 10)', bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=12, title_fontsize=13)
plt.xticks(rotation=45, ha='right')

for p in ax.patches:
    width, height = p.get_width(), p.get_height()
    if height > 3:
        x, y = p.get_xy()
        ax.text(x + width/2, y + height/2, f'{height:.1f}%',
                ha='center', va='center', color='black', fontweight='bold', fontsize=10)

plt.tight_layout()
plt.show()