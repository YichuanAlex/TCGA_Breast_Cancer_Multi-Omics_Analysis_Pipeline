import csv
import os


script_dir = os.path.dirname(os.path.realpath(__file__))


for filename in os.listdir(script_dir):

    if filename.endswith('.csv'):
        csv_path = os.path.join(script_dir, filename)

        output_path = os.path.join(script_dir, 'merged_' + filename)


        with open(csv_path, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)

            next(reader)

            with open(output_path, mode='w', newline='', encoding='utf-8') as outfile:
                writer = csv.writer(outfile)

                for row in reader:

                    merged_data = [row[2].strip() + ' ' + row[3].strip()]
                    writer.writerow(merged_data)

print("CSV文件中的C列和D列数据已合并完成，且每对数据之间添加了一个空格。")