import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/question_1_age_gender_users.csv')
df_agg = df.groupby(['quiz_funnel', 'user_gender'])['total_quiz_users'].sum().reset_index()
df_agg['gender_share'] = df_agg.groupby('quiz_funnel')['total_quiz_users'].transform(lambda x: (x / x.sum()) * 100)
pivot_df = df_agg.pivot(index='quiz_funnel', columns='user_gender', values='gender_share')
funnels_order = ['funnel_1', 'funnel_2', 'funnel_3', 'funnel_4', 'funnel_5', 'funnel_6']
pivot_df = pivot_df.reindex(funnels_order)

sns.set_theme(style="whitegrid")
ax = pivot_df.plot(kind='bar', stacked=True, figsize=(14, 8), colormap='Set2', width=0.7)

plt.title('Співвідношення статі у кожній воронці (%)', fontsize=16, fontweight='bold', pad=20)
plt.ylabel('Частка від загальної кількості користувачів (%)', fontsize=12)
plt.xlabel('Назва воронки', fontsize=12)

plt.legend(title='Стать', bbox_to_anchor=(1.02, 1), loc='upper left')
plt.xticks(rotation=0)

for p in ax.patches:
    width, height = p.get_width(), p.get_height()
    if height > 0:
        x, y = p.get_xy()
        ax.text(x + width/2, y + height/2, f'{height:.1f}%',
                ha='center', va='center', color='white', fontweight='bold', fontsize=11)

plt.tight_layout()
plt.show()