from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import threading
import pandas as pd
from utils.pdf_generator import overlay_name_on_template
from utils.zip_creator import create_certificates_zip

app = Flask(__name__)
CORS(app)

# Increase max content length for large files (up to 500 names)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB

# Configuration
UPLOAD_FOLDER = 'uploads'
GENERATED_PDFS_FOLDER = 'generated_pdfs'
GENERATED_ZIPS_FOLDER = 'generated_zips'
FONTS_FOLDER = 'fonts'

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(GENERATED_PDFS_FOLDER, exist_ok=True)
os.makedirs(GENERATED_ZIPS_FOLDER, exist_ok=True)
os.makedirs(FONTS_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['GENERATED_PDFS_FOLDER'] = GENERATED_PDFS_FOLDER
app.config['GENERATED_ZIPS_FOLDER'] = GENERATED_ZIPS_FOLDER
app.config['FONTS_FOLDER'] = FONTS_FOLDER

# Global progress state (simple in-memory; single-job model)
PROGRESS = {
    'status': 'idle',      # idle | running | done | error
    'total': 0,
    'processed': 0,
    'percent': 0,
    'zip_filename': None,
    'error': None
}

_progress_lock = threading.Lock()

def _reset_progress():
    with _progress_lock:
        PROGRESS.update({'status': 'idle', 'total': 0, 'processed': 0, 'percent': 0, 'zip_filename': None, 'error': None})

def _set_progress(status=None, total=None, processed=None, zip_filename=None, error=None):
    with _progress_lock:
        if status is not None:
            PROGRESS['status'] = status
        if total is not None:
            PROGRESS['total'] = total
        if processed is not None:
            PROGRESS['processed'] = processed
        if zip_filename is not None:
            PROGRESS['zip_filename'] = zip_filename
        if error is not None:
            PROGRESS['error'] = error
        total_v = max(1, PROGRESS['total'])
        PROGRESS['percent'] = int((PROGRESS['processed'] / total_v) * 100)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "Certificate Generator API is running"})

@app.route('/generate', methods=['POST'])
def generate_certificates():
    """
    Generate certificates from template and Excel file
    Accepts template (PDF/Image) and Excel (XLSX) files
    Reads Excel column 'Name' and generates certificates
    """
    try:
        # Check if files are provided
        if 'template' not in request.files or 'excel' not in request.files:
            return jsonify({"error": "Both template and Excel files are required"}), 400
        
        template_file = request.files['template']
        excel_file = request.files['excel']
        
        if template_file.filename == '' or excel_file.filename == '':
            return jsonify({"error": "Both template and Excel files must be selected"}), 400
        
        # Clean previous outputs before starting new generation
        try:
            for filename in os.listdir(app.config['GENERATED_PDFS_FOLDER']):
                file_path = os.path.join(app.config['GENERATED_PDFS_FOLDER'], filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)
            for filename in os.listdir(app.config['GENERATED_ZIPS_FOLDER']):
                file_path = os.path.join(app.config['GENERATED_ZIPS_FOLDER'], filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)
        except Exception:
            pass

        _reset_progress()

        # Save uploaded files
        template_filename = f"template_{template_file.filename}"
        excel_filename = f"data_{excel_file.filename}"
        
        template_path = os.path.join(app.config['UPLOAD_FOLDER'], template_filename)
        excel_path = os.path.join(app.config['UPLOAD_FOLDER'], excel_filename)
        
        template_file.save(template_path)
        excel_file.save(excel_path)
        
        # Read Excel file and extract names (to set totals)
        try:
            df = pd.read_excel(excel_path)
            if 'Name' not in df.columns:
                return jsonify({"error": "Excel file must contain a 'Name' column"}), 400
            names = df['Name'].dropna().astype(str).tolist()
            if len(names) == 0:
                return jsonify({"error": "No names found in the Excel file"}), 400
            if len(names) > 500:
                return jsonify({"error": "Maximum 500 names allowed"}), 400
        except Exception as e:
            return jsonify({"error": f"Error reading Excel file: {str(e)}"}), 400

        # Launch background generation thread
        _set_progress(status='running', total=len(names), processed=0)

        def _worker(template_path_arg, names_arg, excel_path_arg):
            font_path = os.path.join(app.config['FONTS_FOLDER'], 'times-new-roman.ttf')
            try:
                for i, name in enumerate(names_arg, start=1):
                    try:
                        safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).rstrip()
                        output_filename = f"{i}_{safe_name}.pdf"
                        output_path = os.path.join(app.config['GENERATED_PDFS_FOLDER'], output_filename)
                        overlay_name_on_template(
                            template_path=template_path_arg,
                            output_path=output_path,
                            name=name,
                            x=300,
                            y=400,
                            font_size=24,
                            font_path=font_path if os.path.exists(font_path) else None
                        )
                    except Exception as gen_err:
                        # Log and continue with next name
                        print(f"Error generating certificate for {name}: {gen_err}")
                    finally:
                        _set_progress(processed=min(i, PROGRESS['total']))

                # Create zip once all PDFs processed
                zip_path = create_certificates_zip(
                    app.config['GENERATED_PDFS_FOLDER'],
                    app.config['GENERATED_ZIPS_FOLDER']
                )
                zip_filename = os.path.basename(zip_path)
                _set_progress(status='done', zip_filename=zip_filename)
            except Exception as e:
                _set_progress(status='error', error=str(e))
            finally:
                # Cleanup uploaded files
                try:
                    os.remove(template_path_arg)
                except Exception:
                    pass
                try:
                    os.remove(excel_path_arg)
                except Exception:
                    pass

        thread = threading.Thread(target=_worker, args=(template_path, names, excel_path), daemon=True)
        thread.start()

        # Immediate acceptance response
        return jsonify({
            "message": "Generation accepted",
            "total_names": len(names)
        }), 202
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    """Download the generated ZIP file"""
    try:
        file_path = os.path.join(app.config['GENERATED_ZIPS_FOLDER'], filename)
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({"error": "File not found"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/progress', methods=['GET'])
def get_progress():
    """Return current generation progress."""
    with _progress_lock:
        data = dict(PROGRESS)
    # Attach download_url when done
    if data.get('status') == 'done' and data.get('zip_filename'):
        data['download_url'] = f"/download/{data['zip_filename']}"
    return jsonify(data)

@app.route('/api/cleanup', methods=['POST'])
def cleanup_files():
    """Clean up generated files"""
    try:
        # Clean up PDFs
        for filename in os.listdir(app.config['GENERATED_PDFS_FOLDER']):
            file_path = os.path.join(app.config['GENERATED_PDFS_FOLDER'], filename)
            if os.path.isfile(file_path):
                os.remove(file_path)
        
        # Clean up ZIPs
        for filename in os.listdir(app.config['GENERATED_ZIPS_FOLDER']):
            file_path = os.path.join(app.config['GENERATED_ZIPS_FOLDER'], filename)
            if os.path.isfile(file_path):
                os.remove(file_path)
        
        return jsonify({"message": "Files cleaned up successfully"})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
