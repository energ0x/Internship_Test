import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/question_1_best_selling_by_funnel.csv')

df_agg = df.groupby(['quiz_funnel', 'product_name'])['total_purchases'].sum().reset_index()
df_agg['product_share'] = df_agg.groupby('quiz_funnel')['total_purchases'].transform(lambda x: (x / x.sum()) * 100)
pivot_df = df_agg.pivot(index='quiz_funnel', columns='product_name', values='product_share')
product_order = pivot_df.sum().sort_values(ascending=False).index
pivot_df = pivot_df[product_order]

sns.set_theme(style="whitegrid")
ax = pivot_df.plot(kind='bar', stacked=True, figsize=(18, 10), colormap='tab20c', width=0.7)

plt.title('Структура продажів продуктів у кожній воронці (%)', fontsize=18, fontweight='bold', pad=20)
plt.ylabel('Частка від усіх покупок у воронці (%)', fontsize=14)
plt.xlabel('Назва воронки', fontsize=14)

plt.legend(title='Продукти', bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=11)
plt.xticks(rotation=45, ha='right')

for p in ax.patches:
    width, height = p.get_width(), p.get_height()
    if height > 5:
        x, y = p.get_xy()
        ax.text(x + width/2, y + height/2, f'{height:.1f}%',
                ha='center', va='center', color='#444444', fontweight='bold', fontsize=10)

plt.tight_layout()
plt.show()