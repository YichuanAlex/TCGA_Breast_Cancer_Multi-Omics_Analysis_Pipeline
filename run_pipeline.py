import subprocess
import os
import shutil
from pathlib import Path

BASE_DIR = Path(r"c:\Users\24116\Desktop\Bio")

# Add R and Perl to PATH
os.environ["PATH"] = r"C:\Program Files\R\R-4.4.3\bin;" + r"C:\Strawberry\perl\bin;" + os.environ.get("PATH", "")

def run_command(cmd, cwd=None):
    """Run a command and return the result"""
    print(f"\n{'='*60}")
    print(f"Running: {cmd}")
    print(f"Working dir: {cwd or os.getcwd()}")
    print('='*60)
    
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'
        )
        if result.stdout:
            print(result.stdout[:2000])  # Limit output
        if result.stderr:
            print(result.stderr[:2000])
        return result.returncode == 0
    except Exception as e:
        print(f"Error: {e}")
        return False

def copy_outputs(src_dir, dest_dir, patterns=None):
    """Copy output files to destination"""
    dest_dir = Path(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    
    if not src_dir.exists():
        print(f"Source dir not exists: {src_dir}")
        return
    
    patterns = patterns or ['*.txt', '*.csv', '*.tsv', '*.gct', '*.xls', '*.xlsx', '*.pdf', '*.png', '*.jpg', '*.jpeg', '*.Rdata']
    count = 0
    for pattern in patterns:
        for file in src_dir.glob(pattern):
            if file.is_file():
                try:
                    shutil.copy2(file, dest_dir / file.name)
                    print(f"Copied: {file.name}")
                    count += 1
                except Exception as e:
                    print(f"Error copying {file.name}: {e}")
    
    # Also search subdirectories
    for pattern in patterns:
        for file in src_dir.rglob(pattern):
            if file.is_file() and not (dest_dir / file.name).exists():
                try:
                    shutil.copy2(file, dest_dir / file.name)
                    print(f"Copied from subdir: {file.relative_to(src_dir)}")
                    count += 1
                except Exception as e:
                    print(f"Error copying {file}: {e}")
    
    return count

print("="*60)
print("BIOINFORMATICS PIPELINE RUNNER v2")
print("="*60)

# Check dependencies
print("\nChecking dependencies...")
python_ok = shutil.which("python") is not None
r_ok = shutil.which("Rscript") is not None
perl_ok = shutil.which("perl") is not None

print(f"  Python: {'OK' if python_ok else 'NOT FOUND'}")
print(f"  R: {'OK' if r_ok else 'NOT FOUND'}")
print(f"  Perl: {'OK' if perl_ok else 'NOT FOUND'}")

# STEP 1
print("\n\n" + "="*60)
print("STEP 1: Gene matrix conversion")
print("="*60)
step1_dir = BASE_DIR / "step1.基因矩阵化" / "gdc.cart.2024-04-22"
if (step1_dir / "main_转换.py").exists():
    run_command("python main_转换.py", cwd=step1_dir)
if (step1_dir / "main_匹配.py").exists():
    run_command("python main_匹配.py", cwd=step1_dir)
copy_outputs(step1_dir, BASE_DIR / "output1")

# STEP 3
print("\n\n" + "="*60)
print("STEP 3: Cell scoring")
print("="*60)
step3_dir = BASE_DIR / "step3.细胞评分"
if (step3_dir / "main_转换.py").exists():
    run_command("python main_转换.py", cwd=step3_dir)
if r_ok and (step3_dir / "tcgaEstimate.estimate.R").exists():
    run_command("Rscript tcgaEstimate.estimate.R", cwd=step3_dir)
copy_outputs(step3_dir, BASE_DIR / "output3")

# STEP 4
print("\n\n" + "="*60)
print("STEP 4: Clinical data processing")
print("="*60)
step4_dir = BASE_DIR / "step4.临床数据处理"
clinical_script = step4_dir / "gdc_download_20240422_025251.381368" / "main_条件筛选三阴性.py"
if clinical_script.exists():
    run_command(f"python {clinical_script}", cwd=step4_dir)
copy_outputs(step4_dir, BASE_DIR / "output4")

# STEP 5
print("\n\n" + "="*60)
print("STEP 5: Survival analysis")
print("="*60)
step5_dir = BASE_DIR / "step5.评分和生存关系" / "基质细胞和免疫细胞和 score 的关系"
if r_ok and (step5_dir / "tcgaEstimate.Survival.R").exists():
    run_command("Rscript tcgaEstimate.Survival.R", cwd=step5_dir)
copy_outputs(step5_dir, BASE_DIR / "output5")

# STEP 6
print("\n\n" + "="*60)
print("STEP 6: Clinical correlation")
print("="*60)
step6_dir = BASE_DIR / "step6.评分和临床的关系"
if (step6_dir / "合并.py").exists():
    run_command("python 合并.py", cwd=step6_dir)
if r_ok and (step6_dir / "tcgaEstimate.clincialCor.R").exists():
    run_command("Rscript tcgaEstimate.clincialCor.R", cwd=step6_dir)
copy_outputs(step6_dir, BASE_DIR / "output6")

# STEP 7
print("\n\n" + "="*60)
print("STEP 7: Differential analysis")
print("="*60)

# Immune
step7_immune = BASE_DIR / "step7.免疫细胞和基质细胞的差异分析" / "Immune"
if (step7_immune / "Immunetransfer.py").exists():
    run_command("python Immunetransfer.py", cwd=step7_immune)
if r_ok:
    if (step7_immune / "tcgaEstimate.diff.Immune.R").exists():
        run_command("Rscript tcgaEstimate.diff.Immune.R", cwd=step7_immune)
    if (step7_immune / "tcgaEstimate.pheatmap.R").exists():
        run_command("Rscript tcgaEstimate.pheatmap.R", cwd=step7_immune)
copy_outputs(step7_immune, BASE_DIR / "output7")

# Stromal
step7_stromal = BASE_DIR / "step7.免疫细胞和基质细胞的差异分析" / "Stromal"
if (step7_stromal / "Stromaltransfer.py").exists():
    run_command("python Stromaltransfer.py", cwd=step7_stromal)
if r_ok:
    if (step7_stromal / "tcgaEstimate.diff.Stromal.R").exists():
        run_command("Rscript tcgaEstimate.diff.Stromal.R", cwd=step7_stromal)
    if (step7_stromal / "tcgaEstimate.pheatmap.R").exists():
        run_command("Rscript tcgaEstimate.pheatmap.R", cwd=step7_stromal)
copy_outputs(step7_stromal, BASE_DIR / "output7")

# STEP 8
print("\n\n" + "="*60)
print("STEP 8: Venn diagram")
print("="*60)
step8_dir = BASE_DIR / "step8.差异交集和 Venny 图的绘制"
if r_ok and (step8_dir / "tcgaEstimate.venn.R").exists():
    run_command("Rscript tcgaEstimate.venn.R", cwd=step8_dir)
copy_outputs(step8_dir, BASE_DIR / "output8")

# STEP 9
print("\n\n" + "="*60)
print("STEP 9: GO/KEGG enrichment")
print("="*60)
step9_dir = BASE_DIR / "step9.GO 和 KEGG 的富集分析"
if r_ok and (step9_dir / "tcgaEstimate.symbol2id.R").exists():
    run_command("Rscript tcgaEstimate.symbol2id.R", cwd=step9_dir)
step9_go = step9_dir / "GO"
if r_ok and (step9_go / "tcgaEstimate.GO.R").exists():
    run_command("Rscript tcgaEstimate.GO.R", cwd=step9_go)
step9_kegg = step9_dir / "KEGG"
if r_ok and (step9_kegg / "tcgaEstimate.KEGG.R").exists():
    run_command("Rscript tcgaEstimate.KEGG.R", cwd=step9_kegg)
copy_outputs(step9_dir, BASE_DIR / "output9")

# STEP 10
print("\n\n" + "="*60)
print("STEP 10: PPI network")
print("="*60)
step10_dir = BASE_DIR / "step10.蛋白互作网络图" / "最低交互要求分数分类" / "中等置信度 0.400"
if r_ok and (step10_dir.parent.parent / "tcgaEstimate.count.R").exists():
    run_command("Rscript ../../tcgaEstimate.count.R", cwd=step10_dir)
copy_outputs(step10_dir, BASE_DIR / "output10")

# STEP 11
print("\n\n" + "="*60)
print("STEP 11: Gene survival analysis")
print("="*60)
step11_dir = BASE_DIR / "step11.差异基因的生存分析"
if (step11_dir / "new.py").exists():
    run_command("python new.py", cwd=step11_dir)
if perl_ok:
    if (step11_dir / "new.pl").exists():
        run_command("perl new.pl", cwd=step11_dir)
    if (step11_dir / "tcgaEstimate.parepareSurvival.pl").exists():
        run_command("perl tcgaEstimate.parepareSurvival.pl", cwd=step11_dir)
if r_ok and (step11_dir / "tcgaEstimate.Survival.R").exists():
    run_command("Rscript tcgaEstimate.Survival.R", cwd=step11_dir)
copy_outputs(step11_dir, BASE_DIR / "output11")

print("\n\n" + "="*60)
print("PIPELINE COMPLETED!")
print("="*60)
print("\nOutput directories:")
for i in range(1, 12):
    output_dir = BASE_DIR / f"output{i}"
    if output_dir.exists():
        files = list(output_dir.glob("*"))
        print(f"  output{i}: {len(files)} files")
    else:
        print(f"  output{i}: NOT CREATED")
print("="*60)
