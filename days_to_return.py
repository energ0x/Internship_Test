import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/days_to_return.csv')

top_n = 5
df_sorted = df.sort_values(by='occurrences', ascending=False)

top_days = df_sorted.head(top_n).copy()
other_days_count = df_sorted.iloc[top_n:]['occurrences'].sum()

if other_days_count > 0:
    other_row = pd.DataFrame({
        'days_to_refund': ['Other Days'],
        'occurrences': [other_days_count],
        'percent_of_total_refunds': [df_sorted.iloc[top_n:]['percent_of_total_refunds'].sum()]
    })
    plot_data = pd.concat([top_days, other_row], ignore_index=True)
else:
    plot_data = top_days

plt.figure(figsize=(12, 10))
sns.set_theme(style="white")

explode = [0.1 if str(day) == '7' else 0 for day in plot_data['days_to_refund']]

labels = [f"Day {d}" if str(d).isdigit() else d for d in plot_data['days_to_refund']]

plt.pie(
    plot_data['occurrences'],
    labels=labels,
    autopct='%1.1f%%',
    startangle=140,
    colors=sns.color_palette("Set3"),
    explode=explode,
    shadow=True,
    wedgeprops={'edgecolor': 'white', 'linewidth': 1.5}
)

plt.title('Розподіл повернень за кількістю днів від підписки', fontsize=16, fontweight='bold', pad=20)
plt.legend(title="Days to Refund", bbox_to_anchor=(1, 0.5), loc="center left", fontsize=11)

plt.tight_layout()
plt.show()