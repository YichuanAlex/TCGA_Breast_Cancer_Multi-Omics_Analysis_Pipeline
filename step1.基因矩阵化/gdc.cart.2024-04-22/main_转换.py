
import csv


input_filename = 'combined_data.tsv'
output_filename = 'combined_data.csv'


with open(input_filename, 'r', encoding='utf-8') as tsvfile:

    tsvreader = csv.reader(tsvfile, delimiter='\t')


    with open(output_filename, 'w', newline='', encoding='utf-8') as csvfile:

        csvwriter = csv.writer(csvfile, delimiter=',')


        for row in tsvreader:
            csvwriter.writerow(row)