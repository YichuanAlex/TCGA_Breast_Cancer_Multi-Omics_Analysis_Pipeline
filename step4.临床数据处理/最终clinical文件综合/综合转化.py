import os
import csv



def txt_to_csv(txt_file_path, csv_file_path, delimiter=','):

    with open(txt_file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()


    with open(csv_file_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile, delimiter=delimiter)


        for line in lines:

            writer.writerow(line.strip().split())



script_dir = os.path.dirname(os.path.abspath(__file__))


for filename in os.listdir(script_dir):
    if filename.endswith('.txt'):
        txt_file_path = os.path.join(script_dir, filename)
        csv_file_path = os.path.join(script_dir, filename[:-4] + '.csv')
        print(f'Converting {txt_file_path} to {csv_file_path}')
        txt_to_csv(txt_file_path, csv_file_path)

print('All txt files have been converted to csv files.')