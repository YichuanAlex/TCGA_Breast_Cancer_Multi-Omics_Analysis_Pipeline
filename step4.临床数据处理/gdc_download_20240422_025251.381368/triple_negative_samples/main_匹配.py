import os
import json


script_dir = os.path.dirname(os.path.abspath(__file__))


xml_files = [file for file in os.listdir() if file.endswith('.xml')]


with open('metadata.cart.2024-04-22.json', 'r') as f:
    cart_data = json.load(f)


matching_entity_submitter_ids = []


for xml_file in xml_files:

    keyword = xml_file.split('nationwidechildrens.org_clinical.')[1].split('.')[0]


    print(f"正在处理文件：{xml_file}，关键信息为：{keyword}")


    for entity in cart_data:
        for sample in entity['associated_entities']:

            if keyword in sample['entity_submitter_id']:

                matching_entity_submitter_ids.append(sample['entity_submitter_id'])

                print(f"找到匹配样本：{sample['entity_submitter_id']}")


output_file_path = os.path.join(script_dir, 'matching_entity_submitter_ids.txt')
with open(output_file_path, 'w') as output_file:
    for entity_submitter_id in matching_entity_submitter_ids:
        output_file.write(entity_submitter_id + '\n')


print(f"满足条件的数据个数：{len(matching_entity_submitter_ids)}")
print(f"处理结果已保存至：{output_file_path}")
print("处理完成！")
