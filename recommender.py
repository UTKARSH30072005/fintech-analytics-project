import pandas as pd

# load your dataset
df = pd.read_csv("funds.csv")

risk = input("Enter risk (Low/Moderate/High): ")

filtered = df[df['risk_grade'] == risk]

top_funds = filtered.sort_values(by='sharpe_ratio', ascending=False).head(3)

print("\nTop Recommendations:\n")
print(top_funds[['fund_name', 'risk_grade', 'sharpe_ratio']])