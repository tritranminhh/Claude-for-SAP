#!/bin/bash
# Install Windows fonts in WSL for better LibreOffice PDF conversion quality

set -e

echo "=== Installing Windows Fonts in WSL ==="
echo ""

# Install Microsoft Core Fonts
echo "1. Installing Microsoft Core Fonts..."
sudo apt-get update
sudo apt-get install -y ttf-mscorefonts-installer

# Create directory for Windows fonts
echo ""
echo "2. Creating fonts directory..."
sudo mkdir -p /usr/share/fonts/truetype/windows

# Copy Windows fonts
echo ""
echo "3. Copying Windows fonts from /mnt/c/Windows/Fonts..."

# Calibri family
sudo cp /mnt/c/Windows/Fonts/calibri*.ttf /usr/share/fonts/truetype/windows/ 2>/dev/null || echo "  Calibri not found"

# Segoe UI family
sudo cp /mnt/c/Windows/Fonts/segoeui*.ttf /usr/share/fonts/truetype/windows/ 2>/dev/null || echo "  Segoe UI not found"

# Japanese fonts
sudo cp /mnt/c/Windows/Fonts/msgothic.ttc /usr/share/fonts/truetype/windows/ 2>/dev/null || echo "  MS Gothic not found"
sudo cp /mnt/c/Windows/Fonts/msmincho.ttc /usr/share/fonts/truetype/windows/ 2>/dev/null || echo "  MS Mincho not found"

# Garamond
sudo cp /mnt/c/Windows/Fonts/gara*.ttf /usr/share/fonts/truetype/windows/ 2>/dev/null || echo "  Garamond not found"

# Cambria
sudo cp /mnt/c/Windows/Fonts/cambria*.ttf /usr/share/fonts/truetype/windows/ 2>/dev/null || echo "  Cambria not found"

# Refresh font cache
echo ""
echo "4. Refreshing font cache..."
sudo fc-cache -f -v

# Verify installation
echo ""
echo "5. Verifying fonts..."
echo ""
echo "Calibri:"
fc-list | grep -i calibri || echo "  Not found"
echo ""
echo "Segoe UI:"
fc-list | grep -i "segoe ui" || echo "  Not found"
echo ""
echo "MS Gothic:"
fc-list | grep -i gothic || echo "  Not found"
echo ""

echo "=== Installation Complete ==="
