import os
import sys
import pandas as pd
import json


if len(sys.argv) < 2:
    print("Usage: python script.py <filename>")
    sys.exit(1)


filename = sys.argv[1]
with open(filename, 'r') as f:
    data = json.load(f)


rows = []
for item in data:
    data_format = item.get("data_format", "")
    access = item.get("access", "")
    associated_entities = item.get("associated_entities", [{}])[0]
    file_name = item.get("file_name", "")
    submitter_id = item.get("submitter_id", "")
    data_category = item.get("data_category", "")
    annotations = item.get("annotations", [{}])[0]
    analysis = item.get("analysis", {})
    file_size = item.get("file_size", "")
    md5sum = item.get("md5sum", "")
    file_id = item.get("file_id", "")
    data_type = item.get("data_type", "")
    state = item.get("state", "")
    experimental_strategy = item.get("experimental_strategy", "")

    rows.append({
        "data_format": data_format,
        "access": access,
        "associated_entity_entity_submitter_id": associated_entities.get("entity_submitter_id", ""),
        "associated_entity_entity_type": associated_entities.get("entity_type", ""),
        "associated_entity_case_id": associated_entities.get("case_id", ""),
        "associated_entity_entity_id": associated_entities.get("entity_id", ""),
        "file_name": file_name,
        "submitter_id": submitter_id,
        "data_category": data_category,
        "annotation_entity_submitter_id": annotations.get("entity_submitter_id", ""),
        "annotation_notes": annotations.get("notes", ""),
        "annotation_submitter_id": annotations.get("submitter_id", ""),
        "annotation_classification": annotations.get("classification", ""),
        "annotation_entity_id": annotations.get("entity_id", ""),
        "annotation_created_datetime": annotations.get("created_datetime", ""),
        "annotation_annotation_id": annotations.get("annotation_id", ""),
        "annotation_entity_type": annotations.get("entity_type", ""),
        "annotation_updated_datetime": annotations.get("updated_datetime", ""),
        "annotation_case_id": annotations.get("case_id", ""),
        "annotation_state": annotations.get("state", ""),
        "annotation_category": annotations.get("category", ""),
        "annotation_status": annotations.get("status", ""),
        "analysis_workflow_version": analysis.get("workflow_version", ""),
        "analysis_input_files_data_format": analysis.get("input_files", [{}])[0].get("data_format", ""),
        "analysis_input_files_proportion_reads_mapped": analysis.get("input_files", [{}])[0].get("proportion_reads_mapped", ""),
        "analysis_input_files_total_reads": analysis.get("input_files", [{}])[0].get("total_reads", ""),
        "analysis_input_files_access": analysis.get("input_files", [{}])[0].get("access", ""),
        "analysis_input_files_file_name": analysis.get("input_files", [{}])[0].get("file_name", ""),
        "analysis_input_files_wgs_coverage": analysis.get("input_files", [{}])[0].get("wgs_coverage", ""),
        "analysis_input_files_proportion_base_mismatch": analysis.get("input_files", [{}])[0].get("proportion_base_mismatch", ""),
        "analysis_input_files_proportion_reads_duplicated": analysis.get("input_files", [{}])[0].get("proportion_reads_duplicated", ""),
        "analysis_input_files_submitter_id": analysis.get("input_files", [{}])[0].get("submitter_id", ""),
        "analysis_input_files_data_category": analysis.get("input_files", [{}])[0].get("data_category", ""),
        "analysis_input_files_platform": analysis.get("input_files", [{}])[0].get("platform", ""),
        "analysis_input_files_file_size": analysis.get("input_files", [{}])[0].get("file_size", ""),
        "analysis_input_files_created_datetime": analysis.get("input_files", [{}])[0].get("created_datetime", ""),
        "analysis_input_files_average_base_quality": analysis.get("input_files", [{}])[0].get("average_base_quality", ""),
        "analysis_input_files_md5sum": analysis.get("input_files", [{}])[0].get("md5sum", ""),
        "analysis_input_files_updated_datetime": analysis.get("input_files", [{}])[0].get("updated_datetime", ""),
        "analysis_input_files_file_id": analysis.get("input_files", [{}])[0].get("file_id", ""),
        "analysis_input_files_pairs_on_diff_chr": analysis.get("input_files", [{}])[0].get("pairs_on_diff_chr", ""),
        "analysis_input_files_data_type": analysis.get("input_files", [{}])[0].get("data_type", ""),
        "analysis_input_files_average_insert_size": analysis.get("input_files", [{}])[0].get("average_insert_size", ""),
        "analysis_input_files_average_read_length": analysis.get("input_files", [{}])[0].get("average_read_length", ""),
        "analysis_input_files_state": analysis.get("input_files", [{}])[0].get("state", ""),
        "analysis_input_files_experimental_strategy": analysis.get("input_files", [{}])[0].get("experimental_strategy", ""),
        "analysis_updated_datetime": analysis.get("updated_datetime", ""),
        "analysis_workflow_link": analysis.get("workflow_link", ""),
        "analysis_submitter_id": analysis.get("submitter_id", ""),
        "analysis_state": analysis.get("state", ""),
        "analysis_workflow_type": analysis.get("workflow_type", ""),
        "analysis_analysis_id": analysis.get("analysis_id", ""),
        "analysis_created_datetime": analysis.get("created_datetime", "")
    })


df = pd.DataFrame(rows)


output_dir = os.path.dirname(__file__)
output_filename = os.path.join(output_dir, os.path.basename(filename).replace(".json", ".xlsx"))
df.to_excel(output_filename, index=False)

print(f"Excel file saved as {output_filename}")
