import pandas as pd


with open('matching_entity_submitter_ids.txt', 'r') as f:
    conditions = f.read().splitlines()


combined_data = pd.read_csv('combined_data.csv')


filtered_data = combined_data.iloc[:, :2]


condition_columns = [combined_data[condition] for condition in conditions]
filtered_data = pd.concat([filtered_data] + condition_columns, axis=1)


filtered_data.to_csv('filtered_data.csv', index=False)


num_columns_selected = filtered_data.shape[1]
print("共筛选了 {} 列数据。".format(num_columns_selected))
