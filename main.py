from locale import localize

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('data of gurugram real Estate.csv')
#data clealing
df.columns= df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('(', '').str.replace(')', '')
df= df.drop_duplicates()
#numeric data cleaning
df['price']= df['price'].str.replace('₹', '').str.replace(',', '').astype(float)

df['rate_per_sqft']= df['rate_per_sqft'].str.replace('₹', '').str.replace(',', '').astype(int)
#categorical data cleaning
df['status']= df['status'].str.strip().str.lower()
df['locality'] = df['locality'].str.strip().str.lower()
df['rera_approval'] = df['rera_approval'].astype(str).str.strip().str.lower().map({
    'approved by rera': 1,
    'not approved by rera': 0
})
df['flate_type'] = df['flat_type'].str.strip().str.lower()
df.drop_duplicates()
#oustion one which is the coestlies flat in the data ?
cosltiest_flat = df.loc[df['price'].idxmax()]
print(cosltiest_flat)
#oustion number 2 which locality has the highest average price?
highest_avg_price_locality = df.groupby('locality')['price'].mean().idxmax()
print(highest_avg_price_locality)
#which locality has the highest rate per sqft?
highest_avg_rate_per_sqft_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(highest_avg_rate_per_sqft_locality)
#do ready to move properties cost more  than under construction flats?
ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()
if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready to move properties cost more than under construction flats.")
else:   
    print("Under construction flats cost more than ready to move properties.") 
# ouestion number 5 do rera approved properties command a price premium?
rera_approved_avg_price = df[df['rera_approval'] == 1]['price'].mean()
rera_not_approved_avg_price = df[df['rera_approval'] == 0]['price'].mean()
if rera_approved_avg_price > rera_not_approved_avg_price:
    print("RERA approved properties command a price premium.")
else:
    print("RERA approved properties do not command a price premium.")
# how does area impact price?
sans = sns.scatterplot(data=df, x='area', y='price')
plt.show()
# which bhk configuration is most expensive?
avg_price_by_bhk = df.groupby('bhk_count')['price'].mean()

print("Average Price According to BHK:")
print(avg_price_by_bhk)