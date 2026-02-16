# Step-by-Step Installation Guide for Kali Linux

## Complete Setup from Scratch

This guide will walk you through setting up the HIV Report Generator on Kali Linux from start to finish.

---

## Part 1: System Preparation

### Step 1: Open Terminal
Press `Ctrl + Alt + T` to open a terminal window in Kali Linux.

### Step 2: Update System (Optional but Recommended)
```bash
sudo apt update
```

### Step 3: Verify Python Installation
```bash
python3 --version
```
You should see something like: `Python 3.11.x` or higher

If Python is not installed:
```bash
sudo apt install python3 python3-pip -y
```

---

## Part 2: Install Dependencies

### Method A: Automated Setup (Recommended)

#### Step 1: Navigate to Project Directory
```bash
cd /home/claude/hiv_report_generator
```

#### Step 2: Run Setup Script
```bash
chmod +x setup.sh
./setup.sh
```

The script will automatically:
- Check Python installation
- Install all required packages
- Verify installation
- Create output directories
- Check for data files

### Method B: Manual Installation

#### Step 1: Install Python Packages
```bash
sudo pip3 install --break-system-packages pandas openpyxl matplotlib seaborn reportlab numpy
```

Wait for installation to complete (may take 2-5 minutes).

#### Step 2: Verify Installation
```bash
python3 -c "import pandas, matplotlib, seaborn, reportlab, numpy; print('All packages installed successfully!')"
```

You should see: `All packages installed successfully!`

---

## Part 3: Setup Project

### Step 1: Navigate to Project Directory
```bash
cd /home/claude/hiv_report_generator
```

### Step 2: Check Files
```bash
ls -l
```

You should see:
- data_loader.py
- data_processor.py
- visualizations.py
- pdf_generator.py
- report_builder.py
- generate_reports.py
- README.md
- QUICKSTART.md
- setup.sh
- requirements.txt

### Step 3: Make Main Script Executable
```bash
chmod +x generate_reports.py
```

---

## Part 4: Verify Data Files

### Step 1: Check Data Directory
```bash
ls -l /mnt/user-data/uploads/*.xlsx
```

You should see Excel files like:
- sustainability_data_multiple_sources.xlsx
- Central_government_debt_GDP_2015-2023.xlsx
- Real_GDP_growth_2015-2023.xlsx
- And others...

If files are in a different location, note the path for later use.

---

## Part 5: Test the System

### Step 1: List Available Countries
```bash
python3 generate_reports.py --list
```

This should show all 190+ countries organized by region.

### Step 2: Generate Your First Report (Kenya)
```bash
python3 generate_reports.py --country KEN
```

You should see output like:
```
================================================================================
HIV SUSTAINABILITY REPORT GENERATOR
================================================================================
Initializing data loader...
Loading sustainability data...
...
Processing country data...
Generating visualizations...
Generated X charts
Generating PDF report...
PDF generated successfully: /home/claude/hiv_reports_output/KEN/KEN_Executive_Summary_2026-02.pdf
```

### Step 3: Check the Output
```bash
ls -l /home/claude/hiv_reports_output/KEN/
```

You should see:
- KEN_Executive_Summary_2026-02.pdf (the main report)
- charts/ (directory with visualization images)

### Step 4: View the Charts
```bash
ls -l /home/claude/hiv_reports_output/KEN/charts/
```

You'll see PNG files for each chart generated.

---

## Part 6: View Your Report

### Method 1: Command Line PDF Viewer
```bash
evince /home/claude/hiv_reports_output/KEN/KEN_Executive_Summary_2026-02.pdf
```
or
```bash
xdg-open /home/claude/hiv_reports_output/KEN/KEN_Executive_Summary_2026-02.pdf
```

### Method 2: File Manager
1. Open file manager
2. Navigate to: `/home/claude/hiv_reports_output/KEN/`
3. Double-click the PDF file

---

## Part 7: Generate More Reports

### Example 1: Single Country (Uganda)
```bash
python3 generate_reports.py --country UGA
```

### Example 2: Multiple Countries (East Africa)
```bash
python3 generate_reports.py --country KEN UGA TZA RWA ETH
```

### Example 3: Multiple Countries (Southern Africa)
```bash
python3 generate_reports.py --country ZAF ZWE ZMB NAM BWA
```

### Example 4: Specific List
```bash
python3 generate_reports.py --country KEN NGA ZAF BRA IND
```

---

## Part 8: Generate All Reports (Optional)

⚠️ **Warning**: This will generate 190+ reports and takes 30-60 minutes!

```bash
python3 generate_reports.py --all
```

For better control, generate in batches:

```bash
# East Africa
python3 generate_reports.py --country KEN UGA TZA RWA BDI SSD ERI ETH

# West Africa
python3 generate_reports.py --country NGA GHA CIV CMR SEN

# Southern Africa
python3 generate_reports.py --country ZAF ZWE ZMB BWA NAM LSO SWZ MOZ MWI

# Continue for other regions...
```

---

## Part 9: Using Custom Directories

### If Your Data is in a Different Location
```bash
python3 generate_reports.py --country KEN --data /path/to/your/excel/files
```

### If You Want Output in a Different Location
```bash
python3 generate_reports.py --country KEN --output /path/to/output/directory
```

### Both Custom Paths
```bash
python3 generate_reports.py --country KEN \
    --data /path/to/data \
    --output /path/to/output
```

---

## Part 10: Using Jupyter Notebook (Interactive Mode)

### Step 1: Install Jupyter (if not installed)
```bash
pip3 install --break-system-packages jupyter
```

### Step 2: Start Jupyter
```bash
cd /home/claude/hiv_report_generator
jupyter notebook hiv_report_generator.ipynb
```

This will open your web browser with an interactive interface.

### Step 3: Run Cells
Click on each cell and press `Shift + Enter` to run it sequentially.

---

## Troubleshooting Common Issues

### Issue 1: "ModuleNotFoundError: No module named 'pandas'"

**Solution:**
```bash
sudo pip3 install --break-system-packages pandas
```

### Issue 2: "Permission denied"

**Solution:**
```bash
chmod +x generate_reports.py
```

### Issue 3: "No such file or directory" for data

**Solution:** Specify the correct data path:
```bash
python3 generate_reports.py --country KEN --data /correct/path/to/data
```

### Issue 4: Script runs but no charts generated

**Cause:** No data available for that country in the Excel files.  
**Solution:** Try a different country or check your data files.

### Issue 5: Out of memory error

**Solution:** Generate reports in smaller batches (10-20 countries at a time).

### Issue 6: Charts look pixelated

This shouldn't happen - charts are generated at 300 DPI. If it does:
- Check the PNG files directly in the charts/ folder
- They should be high resolution

---

## Quick Reference Commands

```bash
# Navigate to project
cd /home/claude/hiv_report_generator

# List countries
python3 generate_reports.py --list

# Generate single report
python3 generate_reports.py --country KEN

# Generate multiple reports
python3 generate_reports.py --country KEN UGA TZA

# Generate all reports
python3 generate_reports.py --all

# Check output
ls -l /home/claude/hiv_reports_output/

# View help
python3 generate_reports.py --help
```

---

## File Locations Reference

### Project Files
- **Location**: `/home/claude/hiv_report_generator/`
- **Main Script**: `generate_reports.py`
- **Documentation**: `README.md`, `QUICKSTART.md`

### Data Files (Input)
- **Default Location**: `/mnt/user-data/uploads/`
- **Files**: `*.xlsx` (Excel files)

### Generated Reports (Output)
- **Default Location**: `/home/claude/hiv_reports_output/`
- **Structure**: `{COUNTRY_CODE}/` folder for each country
  - PDF report
  - `charts/` subfolder with PNG images

---

## Next Steps After Installation

1. ✅ Generate a test report for Kenya
2. ✅ View the PDF and charts
3. ✅ Review the visualizations
4. Generate reports for your countries of interest
5. Customize visualizations if needed (edit `visualizations.py`)
6. Customize report layout if needed (edit `pdf_generator.py`)

---

## Getting Help

### Documentation
- **Full Documentation**: `cat README.md`
- **Quick Start**: `cat QUICKSTART.md`
- **Project Summary**: `cat PROJECT_SUMMARY.md`
- **This Guide**: `cat INSTALLATION_GUIDE.md`

### Command Help
```bash
python3 generate_reports.py --help
```

### Check Version and Status
```bash
python3 -c "
import pandas as pd
import matplotlib
import reportlab
print('System ready!')
print(f'Pandas: {pd.__version__}')
print(f'Matplotlib: {matplotlib.__version__}')
print(f'ReportLab: {reportlab.Version}')
"
```

---

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] All Python packages installed (pandas, matplotlib, seaborn, reportlab, numpy, openpyxl)
- [ ] Project files present in `/home/claude/hiv_report_generator/`
- [ ] Excel data files available
- [ ] `generate_reports.py` is executable
- [ ] Test report generated successfully (Kenya)
- [ ] PDF can be opened and viewed
- [ ] Charts are visible in the PDF

If all items are checked, you're ready to generate reports!

---

**Last Updated**: February 2026  
**For**: Kali Linux / Debian-based systems  
**Project**: HIV Sustainability Report Generator v1.0
