#!/bin/bash

# HIV Report Generator - Setup Script for Kali Linux
# This script installs all dependencies and sets up the environment

echo "=========================================="
echo "HIV Report Generator - Setup Script"
echo "=========================================="
echo ""

# Color codes for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

# Check if running on Linux
if [[ "$OSTYPE" != "linux-gnu"* ]]; then
    print_warning "This script is designed for Linux systems"
    print_warning "You may need to adapt the commands for your OS"
    echo ""
fi

# Step 1: Check Python installation
echo "Step 1: Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    print_success "Python 3 is installed (version $PYTHON_VERSION)"
else
    print_error "Python 3 is not installed"
    echo "Please install Python 3.8 or higher:"
    echo "  sudo apt update"
    echo "  sudo apt install python3 python3-pip -y"
    exit 1
fi

# Step 2: Check pip installation
echo ""
echo "Step 2: Checking pip installation..."
if command -v pip3 &> /dev/null; then
    print_success "pip3 is installed"
else
    print_error "pip3 is not installed"
    echo "Please install pip3:"
    echo "  sudo apt install python3-pip -y"
    exit 1
fi

# Step 3: Install Python packages
echo ""
echo "Step 3: Installing required Python packages..."
echo "This may take a few minutes..."
echo ""

PACKAGES=(
    "pandas>=2.0.0"
    "openpyxl>=3.1.0"
    "matplotlib>=3.7.0"
    "seaborn>=0.13.0"
    "reportlab>=4.0.0"
    "numpy>=1.24.0"
)

FAILED=0
for package in "${PACKAGES[@]}"; do
    package_name=$(echo "$package" | cut -d'>' -f1)
    echo -n "Installing $package_name... "
    
    if pip3 install --break-system-packages "$package" > /dev/null 2>&1; then
        print_success "installed"
    else
        print_error "failed"
        FAILED=1
    fi
done

if [ $FAILED -eq 1 ]; then
    print_error "Some packages failed to install"
    echo "Try installing them manually:"
    echo "  pip3 install --break-system-packages pandas openpyxl matplotlib seaborn reportlab numpy"
    exit 1
fi

# Step 4: Create output directory
echo ""
echo "Step 4: Creating output directory..."
OUTPUT_DIR="/home/claude/hiv_reports_output"
mkdir -p "$OUTPUT_DIR"
print_success "Output directory created: $OUTPUT_DIR"

# Step 5: Make scripts executable
echo ""
echo "Step 5: Making scripts executable..."
SCRIPT_DIR="/home/claude/hiv_report_generator"
if [ -f "$SCRIPT_DIR/generate_reports.py" ]; then
    chmod +x "$SCRIPT_DIR/generate_reports.py"
    print_success "Made generate_reports.py executable"
else
    print_warning "generate_reports.py not found in $SCRIPT_DIR"
fi

# Step 6: Verify installation
echo ""
echo "Step 6: Verifying installation..."
echo ""

# Test imports
python3 -c "
import sys
import pandas
import openpyxl
import matplotlib
import seaborn
import reportlab
import numpy
print('✓ All packages imported successfully')
" 2>/dev/null

if [ $? -eq 0 ]; then
    print_success "All packages verified"
else
    print_error "Package verification failed"
    exit 1
fi

# Step 7: Check data files
echo ""
echo "Step 7: Checking for data files..."
DATA_DIR="/mnt/user-data/uploads"

if [ -d "$DATA_DIR" ]; then
    EXCEL_COUNT=$(find "$DATA_DIR" -name "*.xlsx" | wc -l)
    if [ "$EXCEL_COUNT" -gt 0 ]; then
        print_success "Found $EXCEL_COUNT Excel files in $DATA_DIR"
    else
        print_warning "No Excel files found in $DATA_DIR"
        echo "Please ensure your data files are in $DATA_DIR"
    fi
else
    print_warning "Data directory not found: $DATA_DIR"
    echo "You may need to specify --data parameter when running"
fi

# Summary
echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
print_success "HIV Report Generator is ready to use"
echo ""
echo "Quick Start:"
echo "  cd $SCRIPT_DIR"
echo "  python3 generate_reports.py --list          # List all countries"
echo "  python3 generate_reports.py --country KEN   # Generate Kenya report"
echo ""
echo "For more information:"
echo "  cat README.md           # Full documentation"
echo "  cat QUICKSTART.md       # Quick start guide"
echo ""
echo "Example reports will be saved to: $OUTPUT_DIR"
echo ""
