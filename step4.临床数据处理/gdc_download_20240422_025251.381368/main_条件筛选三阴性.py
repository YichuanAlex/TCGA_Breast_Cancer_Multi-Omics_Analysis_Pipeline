import os
import shutil
import xml.etree.ElementTree as ET

def parse_xml(xml_file, ns):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    er_status = None
    pr_status = None
    her2_status = None


    for elem in root.findall(f".//{{{ns['brca_shared']}}}breast_carcinoma_estrogen_receptor_status", ns):
        if elem.attrib.get('preferred_name') == "er_status_by_ihc":
            er_status = elem.text.strip() if elem.text else None

    for elem in root.findall(f".//{{{ns['brca_shared']}}}breast_carcinoma_progesterone_receptor_status", ns):
        if elem.attrib.get('preferred_name') == "pr_status_by_ihc":
            pr_status = elem.text.strip() if elem.text else None

    for elem in root.findall(f".//{{{ns['brca_shared']}}}lab_proc_her2_neu_immunohistochemistry_receptor_status", ns):
        if elem.attrib.get('preferred_name') == "her2_status_by_ihc":
            her2_status = elem.text.strip() if elem.text else None

    return er_status, pr_status, her2_status

def copy_xml_files(source_folder, dest_folder, ns):
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)

    for dirpath, dirnames, filenames in os.walk(source_folder):
        for filename in filenames:
            if filename.endswith('.xml'):
                source_path = os.path.join(dirpath, filename)
                er_status, pr_status, her2_status = parse_xml(source_path, ns)

                if er_status is None or pr_status is None or her2_status is None:
                    print(f"Error: Missing one or more of the required fields in {source_path}")
                    continue

                if er_status == "Negative" and pr_status == "Negative" and her2_status == "Negative":
                    print(f"Found a triple negative breast cancer sample in {source_path}")
                    dest_file_path = os.path.join(dest_folder, filename)
                    if not os.path.exists(dest_file_path):
                        shutil.copy(source_path, dest_file_path)
                    else:
                        print(f"Error: Destination file {dest_file_path} already exists")

def main():
    current_path = os.getcwd()
    triple_negative_folder = os.path.join(current_path, 'triple_negative_samples')
    ns = {'brca_shared': 'http://tcga.nci/bcr/xml/clinical/brca/shared/2.7'}
    copy_xml_files(current_path, triple_negative_folder, ns)

if __name__ == "__main__":
    main()