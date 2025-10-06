# Bot MCF - Automated File Processing System

A Python-based RPA (Robotic Process Automation) bot designed to automate file upload and processing tasks through a web interface. The system includes database management, file scanning, and automated browser interactions.

## Features

- 🤖 **Automated Web Navigation**: Browser automation for login and navigation
- 📁 **File Scanner**: Recursively scans directories for new image files
- 🗃️ **Database Management**: SQLite database for tracking file states
- 🔄 **Batch Processing**: Processes multiple files with retry mechanisms
- 📊 **Status Tracking**: Tracks files through pending, completed, error, and moved states
- 🚀 **Error Handling**: Robust error handling with automatic retries
- 📋 **File Organization**: Automatically moves processed files to appropriate folders

## Project Structure

```
Bot MCF/
├── main.py                 # Simple execution entry point
├── maindb.py              # Main database-driven execution
├── coordenadas.py         # Utility for capturing screen coordinates
├── mover_lotes.py         # Batch file moving operations
├── bot/                   # Browser automation modules
│   ├── navegador.py       # Browser opening and navigation
│   ├── login.py          # Authentication handling
│   ├── seleccion_pestaña.py # Tab/menu selection
│   ├── subir_archivo.py   # File upload automation
│   ├── boton_continuar.py # Continue button interactions
│   ├── boton_validad.py   # Validation checkbox handling
│   └── terminar.py        # Safe program termination
├── db/                    # Database operations
│   ├── db.py             # Core database functions
│   ├── scanner.py        # Directory scanning and file detection
│   ├── reset.py          # Database reset utilities
│   └── modificar.py      # Database schema modifications
└── assets/               # UI element images for automation
    └── botones/          # Button and UI element screenshots
```

## Requirements

- Python 3.8+
- Windows OS (uses pyautogui for screen automation)
- Chrome/Firefox browser
- Access to target web application

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/bot-mcf.git
cd bot-mcf
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create configuration file:
```python
# confi.py (not included in repo for security)
USUARIO = "your_username"
PASSWORD = "your_password"
RUTA_ARCHIVOS = r"C:\path\to\your\files"
RUTA_TERMINADOS = r"C:\path\to\completed"
RUTA_ERRORES = r"C:\path\to\errors"
PAUSA_GENERAL = 1.0

COORDENADAS = {
    "campo_busqueda": (960, 540),
    "campo_usuario": (960, 400),
    "campo_password": (960, 450),
    "btn_login": (960, 500),
    # Add all required coordinates...
}
```

## Usage

### Database-Driven Processing (Recommended)

```bash
python maindb.py
```

This will:
1. Scan the configured directory for new files
2. Validate file naming format (3 letters + 12 digits)
3. Open browser and authenticate
4. Process all pending files with retry logic
5. Update database with results

### Simple Processing

```bash
python main.py
```

Basic processing without database integration.

### Utility Scripts

- **Coordinate Capture**: `python coordenadas.py` - Capture screen coordinates for UI elements
- **File Organization**: `python mover_lotes.py` - Move completed/error files to subfolders
- **Database Reset**: `python db/reset.py` - Reset file statuses or clear database

## Configuration

### Screen Coordinates
Use `coordenadas.py` to capture the exact pixel coordinates for UI elements in your target application. Update the `COORDENADAS` dictionary in `confi.py` with these values.

### File Naming Convention
Files must follow the pattern: **3 letters + 12 digits** (e.g., `WVU506088108420.png`)

### Database Schema
The system tracks files with the following states:
- `pendiente` - Ready for processing
- `terminado` - Successfully processed
- `error` - Processing failed
- `movido` - File moved to final location

## Safety Features

- **ESC Key**: Press ESC at any time to safely terminate the program
- **Retry Logic**: Up to 3 attempts per file with error recovery
- **State Persistence**: Database maintains processing state across runs
- **File Validation**: Format checking before processing

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/improvement`)
5. Create Pull Request

## Security Notes

- `confi.py` contains sensitive information and is excluded from version control
- Ensure proper access controls for the database file
- Review and validate all screen coordinates before production use

## License

This project is intended for internal use. Please review your organization's policies before distribution.

## Troubleshooting

### Common Issues

1. **Screen Resolution**: Coordinate values may need adjustment for different screen resolutions
2. **UI Changes**: Button locations may change if the target application updates
3. **File Permissions**: Ensure the bot has read/write access to all configured directories

### Debug Mode

Enable debug output by modifying the logging statements in individual modules.

## Support

For issues and questions, please create an issue in the GitHub repository or contact the development team.