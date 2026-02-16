# HIV Report Generator - Quick Start Guide

## Installation on Kali Linux

### 1. Install Python Dependencies

```bash
# Install required Python packages
sudo pip3 install --break-system-packages pandas openpyxl matplotlib seaborn reportlab numpy
```

### 2. Navigate to Project Directory

```bash
cd /home/claude/hiv_report_generator
```

### 3. Make Script Executable

```bash
chmod +x generate_reports.py
```

## Basic Usage

### List All Available Countries

```bash
python3 generate_reports.py --list
```

### Generate Report for Single Country

```bash
# Example: Kenya
python3 generate_reports.py --country KEN

# Example: South Africa
python3 generate_reports.py --country ZAF

# Example: Uganda
python3 generate_reports.py --country UGA
```

### Generate Reports for Multiple Countries

```bash
# Eastern Africa countries
python3 generate_reports.py --country KEN UGA TZA RWA ETH

# Southern Africa countries
python3 generate_reports.py --country ZAF BWA NAM LSO SWZ ZWE

# West Africa countries
python3 generate_reports.py --country NGA GHA CIV SEN
```

### Generate Reports for ALL Countries

⚠️ This will generate 190+ reports and may take 1-2 hours!

```bash
python3 generate_reports.py --all
```

## Common Country Codes

### Eastern and Southern Africa
- KEN - Kenya
- UGA - Uganda
- TZA - Tanzania
- RWA - Rwanda
- ETH - Ethiopia
- ZAF - South Africa
- ZWE - Zimbabwe
- ZMB - Zambia
- MWI - Malawi
- MOZ - Mozambique
- BWA - Botswana
- NAM - Namibia
- LSO - Lesotho
- SWZ - Eswatini

### Western and Central Africa
- NGA - Nigeria
- GHA - Ghana
- CIV - Côte d'Ivoire
- CMR - Cameroon
- SEN - Senegal
- MLI - Mali
- BFA - Burkina Faso
- NER - Niger
- TCD - Chad
- COD - Democratic Republic of Congo

### Latin America and Caribbean
- BRA - Brazil
- MEX - Mexico
- COL - Colombia
- ARG - Argentina
- HTI - Haiti
- DOM - Dominican Republic
- JAM - Jamaica

### Asia and Pacific
- IND - India
- CHN - China
- THA - Thailand
- IDN - Indonesia
- PHL - Philippines
- VNM - Vietnam
- MMR - Myanmar

## Output Structure

Reports are generated in: `/home/claude/hiv_reports_output/`

Example structure:
```
hiv_reports_output/
├── KEN/
│   ├── KEN_Executive_Summary_2026-02.pdf  <- Main report
│   └── charts/                             <- All visualizations
│       ├── gdp_growth_trend.png
│       ├── debt_indicators_trends.png
│       ├── health_expenditure_trends.png
│       └── ...
```

## Custom Directories

### Use Custom Data Directory

```bash
python3 generate_reports.py --country KEN --data /path/to/your/excel/files
```

### Use Custom Output Directory

```bash
python3 generate_reports.py --country KEN --output /path/to/output
```

## Troubleshooting

### Missing Package Error

```bash
# Install the missing package
sudo pip3 install --break-system-packages <package-name>
```

### Permission Denied

```bash
# Make script executable
chmod +x generate_reports.py
```

### Out of Memory

Generate reports in smaller batches instead of using `--all`:

```bash
# Batch 1: East Africa
python3 generate_reports.py --country KEN UGA TZA RWA

# Batch 2: West Africa  
python3 generate_reports.py --country NGA GHA CIV SEN

# etc...
```

## Tips for Best Results

1. **Start with one country** to verify everything works
2. **Check the PDF** and charts in the output directory
3. **Generate in batches** of 10-20 countries for better performance
4. **Close other applications** to free up memory
5. **Use full country codes** (3 letters, e.g., KEN not KE)

## Getting Help

```bash
# Show help message with all options
python3 generate_reports.py --help
```

## Example: Complete Workflow

```bash
# 1. List available countries
python3 generate_reports.py --list | grep "Eastern"

# 2. Generate report for Kenya
python3 generate_reports.py --country KEN

# 3. Check the output
ls -lh /home/claude/hiv_reports_output/KEN/
ls -lh /home/claude/hiv_reports_output/KEN/charts/

# 4. View the PDF
# Use your preferred PDF viewer
```

## Next Steps

- See `README.md` for detailed documentation
- Open `hiv_report_generator.ipynb` in Jupyter for interactive use
- Customize visualizations in `visualizations.py`
- Modify report layout in `pdf_generator.py`

## Support

For issues or questions, refer to:
- README.md (full documentation)
- Code comments in each module
- Example output in /mnt/user-data/outputs/KEN/
