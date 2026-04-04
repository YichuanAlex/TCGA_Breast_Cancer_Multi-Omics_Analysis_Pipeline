import os
import glob
import pandas as pd

def merge_tsv_files(base_path):

    subdirs = [x[0] for x in os.walk(base_path)]
    merged_data = None


    for subdir in subdirs:

        tsv_files = glob.glob(os.path.join(subdir, 'extracted_*.tsv'))

        for file in tsv_files:
            try:

                data = pd.read_csv(file, sep='\t', header=0)

                if merged_data is None:
                    merged_data = data
                else:

                    merged_data = pd.merge(merged_data, data, on=[merged_data.columns[0], merged_data.columns[1]], how='outer')
                print(f"Successfully processed: {file}")
            except Exception as e:
                print(f"Failed to process {file}: {e}")


    if merged_data is None:
        print("No 'extracted_' tsv files found.")
        return


    merged_data.drop_duplicates(subset=merged_data.columns[:2], inplace=True)


    output_file = os.path.join(base_path, 'combined_data.tsv')
    try:
        merged_data.to_csv(output_file, sep='\t', index=False)
        print(f'Merged data saved to {output_file}')
    except Exception as e:
        print(f"Failed to save combined data: {e}")


if __name__ == "__main__":
    merge_tsv_files(os.getcwd())
