import csv

def csv_to_txt(csv_file, txt_file):
    with open(csv_file, 'r', encoding='utf-8') as csv_in:
        csv_reader = csv.reader(csv_in)
        with open(txt_file, 'w', encoding='utf-8') as txt_out:
            for row in csv_reader:
                txt_out.write('\t'.join(row[1:]) + '\n')

csv_to_txt('symbol_data.csv', 'symbol_data.txt')
