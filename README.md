# TEDAŞ Meter Reader

A beautiful web-based OBIS data parser for TEDAŞ (Turkish Electricity Distribution Company) electronic electricity meters, featuring the Catppuccin color scheme.

## Features

- 📊 Parse and visualize OBIS meter data
- 🎨 Catppuccin theme (Mocha dark & Latte light modes)
- 🌙 Dark/Light mode toggle with localStorage persistence
- ⚡ Energy consumption tracking
- 📈 Demand data analysis
- 🔔 Events & alarms monitoring
- ⚠️ Power loss tracking with duration calculations
- 🔌 Voltage & current measurements
- 📤 Export to CSV/JSON
- 🔍 Search and filter capabilities

## Usage

1. Open `reader.html` in your browser
2. Upload your TEDAŞ meter data file
3. View parsed data across multiple tabs
4. Toggle between dark and light themes
5. Export data as needed

## OBIS Codes Support

Supports comprehensive OBIS code parsing including:
- Energy registers (active, reactive)
- Maximum demand values
- Instantaneous measurements
- Event logs and power quality data
- Status flags (64-bit F.F.0/F.F.1 codes)
- Power loss logs with timestamps

## Theme

Uses the beautiful [Catppuccin](https://github.com/catppuccin/catppuccin) color palette:
- **Mocha** (Dark mode) - Default
- **Latte** (Light mode) - Toggle available

## Files

- `reader.html` - Main application (standalone, no dependencies)
- `decomp.py` - Decompression utility for LZ-compressed meter data

## License

MIT

---

*Shamelessly vibe-coded by Deniz ✨*
