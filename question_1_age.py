import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/question_1_age_gender_users.csv')

bins = [17, 24, 34, 44, 54, 64, 150]
labels = ['18–24', '25–34', '35–44', '45–54', '55–64', '65+']
df['age_group'] = pd.cut(df['user_age'], bins=bins, labels=labels, right=True)
df_agg = df.groupby(['quiz_funnel', 'age_group'], observed=False)['total_buyers'].sum().reset_index()
df_agg['age_share'] = df_agg.groupby('quiz_funnel')['total_buyers'].transform(lambda x: (x / x.sum()) * 100)
pivot_df = df_agg.pivot(index='quiz_funnel', columns='age_group', values='age_share')
funnels_order = ['funnel_1', 'funnel_2', 'funnel_3', 'funnel_4', 'funnel_5', 'funnel_6']
pivot_df = pivot_df.reindex(funnels_order)

sns.set_theme(style="whitegrid")

ax = pivot_df.plot(kind='bar', stacked=True, figsize=(16, 9), colormap='Set3', width=0.75)

plt.title('Вік покупців у кожній воронці (%)', fontsize=18, fontweight='bold', pad=20)
plt.ylabel('Частка від усіх покупців (%)', fontsize=14)
plt.xlabel('Назва воронки', fontsize=14)

plt.legend(title='Вікова група', bbox_to_anchor=(1.02, 1), loc='upper left', fontsize=12)
plt.xticks(rotation=0)

for p in ax.patches:
    width, height = p.get_width(), p.get_height()
    if height > 3:
        x, y = p.get_xy()
        ax.text(x + width/2, y + height/2, f'{height:.1f}%',
                ha='center', va='center', color='#444444', fontweight='bold', fontsize=10)

plt.tight_layout()
plt.show()