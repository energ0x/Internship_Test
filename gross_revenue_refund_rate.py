import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates

df = pd.read_csv('data/cohort_refunds_data.csv')
df['cohort_week'] = pd.to_datetime(df['cohort_week'])
country_order = ['United States', 'United Kingdom', 'Canada', 'Other']

sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(3, 1, figsize=(16, 20), sharex=False)
plt.subplots_adjust(hspace=0.4)
palette = sns.color_palette("Set2", n_colors=4)

#1: Gross Revenue
sns.lineplot(data=df, x='cohort_week', y='total_gross_revenue', hue='country_group', hue_order=country_order, palette=palette, marker='o', linewidth=2.5, ax=axes[0])
axes[0].set_title('1. Total Gross Revenue by Weekly Cohort ($)', fontsize=16, fontweight='bold', pad=15)
axes[0].set_ylabel('Gross Revenue ($)', fontsize=12)
axes[0].legend(title='Country Group', bbox_to_anchor=(1.02, 1), loc='upper left')

#2: Refund Rate
sns.lineplot(data=df, x='cohort_week', y='refund_rate_percent', hue='country_group', hue_order=country_order, palette=palette, marker='s', linewidth=2, ax=axes[1])
axes[1].set_title('2. Refund Rate by Weekly Cohort (%)', fontsize=16, fontweight='bold', pad=15)
axes[1].set_ylabel('Refund Rate (%)', fontsize=12)
axes[1].legend(title='Country Group', bbox_to_anchor=(1.02, 1), loc='upper left')

#3: Average Days to Refund
sns.scatterplot(data=df, x='cohort_week', y='avg_days_to_refund', hue='country_group', hue_order=country_order, palette=palette, s=100, alpha=0.8, ax=axes[2])
for idx, country in enumerate(country_order):
    country_data = df[(df['country_group'] == country) & (df['avg_days_to_refund'].notnull())]
    if not country_data.empty:
        axes[2].plot(country_data['cohort_week'], country_data['avg_days_to_refund'], color=palette[idx], linewidth=1, linestyle='--', alpha=0.5)

axes[2].set_title('3. Average Days from Subscription to Refund', fontsize=16, fontweight='bold', pad=15)
axes[2].set_ylabel('Days to Refund', fontsize=12)
axes[2].legend(title='Country Group', bbox_to_anchor=(1.02, 1), loc='upper left')

for ax in axes:
    ax.set_xlabel('Тиждень когорти (Початок тижня)', fontsize=12)
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
    ax.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()