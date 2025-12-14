# Certificate Generator

A modern web application for generating professional certificates in bulk. Built with React frontend and Flask backend, this tool allows you to upload certificate data and generate beautiful PDF certificates automatically.

## Features

- 📄 **Bulk Certificate Generation**: Generate multiple certificates from a single data file
- 🎨 **Professional Design**: Beautiful, customizable certificate templates
- 📊 **Multiple Data Formats**: Support for CSV, Excel, and JSON file uploads
- 📦 **Batch Processing**: Download all certificates as a single ZIP archive
- 🎯 **Real-time Progress**: Live progress tracking during generation
- 🔧 **Easy to Use**: Intuitive drag-and-drop interface
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Project Structure

```
certificate-generator/
├── backend/                 # Flask API server
│   ├── app.py              # Main Flask application
│   ├── requirements.txt    # Python dependencies
│   ├── utils/              # Utility modules
│   │   ├── pdf_generator.py # PDF generation logic
│   │   └── zip_creator.py   # ZIP file creation
│   ├── uploads/            # Temporary file uploads
│   ├── generated_pdfs/     # Generated PDF certificates
│   ├── generated_zips/     # ZIP archives
│   └── fonts/              # Custom fonts (Times New Roman)
├── frontend/               # React application
│   ├── src/
│   │   ├── App.jsx         # Main React component
│   │   ├── App.css         # Global styles
│   │   └── components/     # React components
│   │       ├── FileUpload.jsx
│   │       └── ProgressBar.jsx
│   ├── package.json        # Node.js dependencies
│   └── tailwind.config.js  # Tailwind CSS configuration
└── README.md
```

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

## Installation

### Backend Setup

1. Navigate to the backend directory:

   ```bash
   cd certificate-generator/backend
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:

   ```bash
   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

4. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Frontend Setup

1. Navigate to the frontend directory:

   ```bash
   cd certificate-generator/frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

## Usage

### Starting the Application

1. **Start the Backend Server**:

   ```bash
   cd certificate-generator/backend
   python app.py
   ```

   The API server will run on `http://localhost:5000`

2. **Start the Frontend Development Server**:
   ```bash
   cd certificate-generator/frontend
   npm run dev
   ```
   The React app will run on `http://localhost:5173`

### Using the Application

1. **Upload Certificate Data**:

   - Prepare your certificate data in CSV, Excel, or JSON format
   - Drag and drop the file or click to browse
   - The application will process and preview your data

2. **Generate Certificates**:

   - Review the certificate data preview
   - Click "Generate Certificates" to create PDFs
   - Monitor the progress bar during generation

3. **Download Results**:
   - Once generation is complete, download the ZIP archive
   - Extract the ZIP to access individual PDF certificates

### Data Format

Your certificate data should include the following fields:

```json
[
  {
    "id": "CERT001",
    "name": "John Doe",
    "course": "Advanced React Development",
    "date": "December 15, 2024"
  }
]
```

## API Endpoints

- `GET /api/health` - Health check
- `POST /api/upload` - Upload certificate data file
- `POST /api/generate-certificates` - Generate certificates from data
- `GET /api/download/<filename>` - Download generated files
- `POST /api/cleanup` - Clean up generated files

## Customization

### Adding Custom Fonts

1. Place your font files in the `backend/fonts/` directory
2. Update the `register_fonts()` function in `pdf_generator.py`
3. Modify the certificate template as needed

### Styling the Frontend

The application uses Tailwind CSS for styling. You can customize the design by:

1. Modifying `tailwind.config.js` for theme changes
2. Updating component styles in the React components
3. Adding custom CSS in `App.css`

## Development

### Backend Development

- The Flask app runs in debug mode by default
- API endpoints are documented in `app.py`
- Utility functions are modularized in the `utils/` directory

### Frontend Development

- Built with Vite for fast development
- Uses React 18 with modern hooks
- Styled with Tailwind CSS
- Includes hot reload for development

## Troubleshooting

### Common Issues

1. **Port Already in Use**:

   - Change the port in `app.py` (backend) or `vite.config.js` (frontend)

2. **Missing Dependencies**:

   - Run `pip install -r requirements.txt` (backend)
   - Run `npm install` (frontend)

3. **File Upload Issues**:

   - Check file size limits
   - Ensure file format is supported (CSV, Excel, JSON)

4. **PDF Generation Errors**:
   - Verify font files are in the `fonts/` directory
   - Check certificate data format

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:

- Create an issue in the repository
- Check the troubleshooting section
- Review the API documentation

---

Built with ❤️ using React, Flask, and Tailwind CSS

## Quick Start

### Backend

```bash
python -m venv venv
# macOS/Linux
source venv/bin/activate
# Windows
.\venv\Scripts\activate

pip install -r backend/requirements.txt
cd backend && python app.py
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Frontend Environment

Create a file named `.env` in `frontend/` with:

```
VITE_API_URL=http://localhost:5000
```

### Run both servers together

- macOS/Linux: `./run_local.sh`
- Windows: `run_local.bat`
