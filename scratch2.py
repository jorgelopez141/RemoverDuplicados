#%%
import pandas as pd 
import numpy as np

np.random.seed(0)
categorical1 = np.random.choice(['A', 'B', 'C'], 20)
categorical2 = np.random.choice(['X', 'Y', 'Z'], 20)
categorical3 = np.random.choice(['Cat1', 'Cat2', 'Cat3'], 20)
numeric1 = np.random.randint(1, 100, 20)
numeric2 = np.random.uniform(0, 1, 20)

df = pd.DataFrame({
    'Category1': categorical1,
    'Category2': categorical2,
    'Category3': categorical3,
    'Numeric1': numeric1,
    'Numeric2': numeric2
})

print(df)

#%%

df.drop_duplicates(subset=['categorical1','categorical2'], keep='first', inplace=True)