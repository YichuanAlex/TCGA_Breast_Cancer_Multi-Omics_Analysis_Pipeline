import os
import json
import pandas as pd

def extract_data():

    current_folder = os.path.dirname(os.path.abspath(__file__))


    json_path = os.path.join(current_folder, 'metadata.cart.2024-04-22.json')
    with open(json_path, 'r') as file:
        metadata = json.load(file)


    for subdir in os.listdir(current_folder):
        full_subdir = os.path.join(current_folder, subdir)
        if os.path.isdir(full_subdir):

            tsv_files = [f for f in os.listdir(full_subdir) if f.endswith('.tsv')]
            if not tsv_files:
                print(f"No .tsv files found in {subdir}. Skipping.")
                continue


            submitter_id = None
            for item in metadata:
                if item['file_id'] == subdir:
                    submitter_id = item['associated_entities'][0]['entity_submitter_id']
                    break
            if submitter_id is None:
                print(f"No metadata found for {subdir}. Skipping.")
                continue


            for tsv_file in tsv_files:
                tsv_path = os.path.join(full_subdir, tsv_file)
                try:

                    df = pd.read_csv(tsv_path, sep='\t', skiprows=lambda x: x in [0, 2, 3, 4, 5])
                    df = df[['gene_id', 'gene_name', 'unstranded']]
                    df.rename(columns={'unstranded': submitter_id}, inplace=True)


                    output_path = os.path.join(full_subdir, f"extracted_{tsv_file}")
                    df.to_csv(output_path, sep='\t', index=False)
                    print(f"Processed and saved: {output_path}")
                except Exception as e:
                    print(f"Failed to process {tsv_path}: {str(e)}")


extract_data()