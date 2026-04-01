import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/question_1_table.csv')

sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(3, 2, figsize=(18, 18))
plt.subplots_adjust(hspace=0.5)

#1: Які quiz_funnel найкраще себе показали (Середня конверсія)
funnel_cr = df.groupby('quiz_funnel')['conversion_rate_percent'].mean().reset_index()
funnel_cr = funnel_cr.sort_values('conversion_rate_percent', ascending=False)

sns.barplot(data=funnel_cr, x='quiz_funnel', y='conversion_rate_percent', ax=axes[0, 0], palette="viridis")
axes[0, 0].set_title('1. Середня конверсія за Воронками (%)', fontsize=14, fontweight='bold')
axes[0, 0].set_ylabel('Конверсія (%)')
axes[0, 0].set_xlabel('Назва воронки (quiz_funnel)')
axes[0, 0].tick_params(axis='x', rotation=45)

#2: У які дати були найвищі показники конверсії (Середня конверсія за місяцями)
month_cr = df.groupby('cohort_month')['conversion_rate_percent'].mean().reset_index()
month_cr = month_cr.sort_values('cohort_month')

sns.lineplot(data=month_cr, x='cohort_month', y='conversion_rate_percent', ax=axes[0, 1], marker='o', linewidth=2, color='coral')
axes[0, 1].set_title('2. Динаміка середньої конверсії за Часом (%)', fontsize=14, fontweight='bold')
axes[0, 1].set_ylabel('Конверсія (%)')
axes[0, 1].set_xlabel('Когорта (Місяць)')
axes[0, 1].tick_params(axis='x', rotation=45)

#3: Які quiz_funnel привели найбільше користувачів (Сума total_quiz_users)
funnel_users = df.groupby('quiz_funnel')['total_quiz_users'].sum().reset_index()
funnel_users = funnel_users.sort_values('total_quiz_users', ascending=False)

sns.barplot(data=funnel_users, x='quiz_funnel', y='total_quiz_users', ax=axes[1, 0], palette="mako")
axes[1, 0].set_title('3. Загальна кількість користувачів з квізу за Воронками', fontsize=14, fontweight='bold')
axes[1, 0].set_ylabel('К-сть користувачів')
axes[1, 0].set_xlabel('Назва воронки (quiz_funnel)')
axes[1, 0].tick_params(axis='x', rotation=45)

#4: У які дати прийшло найбільше користувачів (Сума total_quiz_users за місяцями)
month_users = df.groupby('cohort_month')['total_quiz_users'].sum().reset_index()
month_users = month_users.sort_values('cohort_month')

sns.lineplot(data=month_users, x='cohort_month', y='total_quiz_users', ax=axes[1, 1], marker='o', linewidth=2, color='teal')
axes[1, 1].set_title('4. Динаміка трафіку на квізи за Часом', fontsize=14, fontweight='bold')
axes[1, 1].set_ylabel('К-сть користувачів')
axes[1, 1].set_xlabel('Когорта (Місяць)')
axes[1, 1].tick_params(axis='x', rotation=45)

#5: Які quiz_funnel привели найбільше підписників (Сума total_purchased_users)
funnel_purchases = df.groupby('quiz_funnel')['total_purchased_users'].sum().reset_index()
funnel_purchases = funnel_purchases.sort_values('total_purchased_users', ascending=False)

sns.barplot(data=funnel_purchases, x='quiz_funnel', y='total_purchased_users', ax=axes[2, 0], palette="rocket")
axes[2, 0].set_title('5. Загальна кількість підписників за Воронками', fontsize=14, fontweight='bold')
axes[2, 0].set_ylabel('К-сть покупців')
axes[2, 0].set_xlabel('Назва воронки (quiz_funnel)')
axes[2, 0].tick_params(axis='x', rotation=45)

#6: У які дати прийшло найбільше підписників (Сума total_purchased за місяцями)
month_purchases = df.groupby('cohort_month')['total_purchased_users'].sum().reset_index()
month_purchases = month_purchases.sort_values('cohort_month')

sns.lineplot(data=month_purchases, x='cohort_month', y='total_purchased_users', ax=axes[2, 1], marker='o', linewidth=2, color='crimson')
axes[2, 1].set_title('6. Динаміка кількості підписників за Часом', fontsize=14, fontweight='bold')
axes[2, 1].set_ylabel('К-сть покупців')
axes[2, 1].set_xlabel('Когорта (Місяць)')
axes[2, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()