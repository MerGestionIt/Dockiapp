import os
from datetime import datetime
from layers.business_logic.parsers.excel_parser import ExcelParser
from layers.business_logic.parsers.csv_parser import CSVParser
from layers.business_logic.parsers.docx_parser import DocxParser
from layers.business_logic.parsers.pdf_parser import PDFParser
from layers.data_storage.form_repository import FormRepository

class DigitizerService:
    def __init__(self):
        self.repository = FormRepository()
        self.excel_parser = ExcelParser()
        self.csv_parser = CSVParser()
        self.docx_parser = DocxParser()
        self.pdf_parser = PDFParser()

    def digitize_file(self, file_path, form_name, form_version):
        ext = os.path.splitext(file_path)[1].lower()

        if ext in [".xlsx", ".xls"]:
            raw_fields = self.excel_parser.parse(file_path)
        elif ext == ".csv":
            raw_fields = self.csv_parser.parse(file_path)
        elif ext in [".docx", ".doc"]:
            raw_fields = self.docx_parser.parse(file_path)
        elif ext == ".pdf":
            raw_fields = self.pdf_parser.parse(file_path)
        else:
            raise ValueError(f"Formato de archivo no soportado: {ext}")

        # Agrupar campos para aprovechar el espacio (hasta 4 campos normales o bloques de términos por paso)
        steps = []
        step_number = 1
        current_step_fields = []
        current_weight = 0

        for field in raw_fields:
            # Calcular peso visual del campo
            weight = 2 if field["type"] in ["terms_box", "address_verify"] else 1
            
            if current_weight + weight > 4 and current_step_fields:
                steps.append({
                    "step_number": step_number,
                    "title": f"Sección {step_number}",
                    "fields": current_step_fields
                })
                step_number += 1
                current_step_fields = []
                current_weight = 0

            current_step_fields.append(field)
            current_weight += weight

        if current_step_fields:
            steps.append({
                "step_number": step_number,
                "title": f"Sección {step_number}",
                "fields": current_step_fields
            })

        clean_name = form_name.strip()
        code_prefix = form_version.split()[0] if form_version else "01.0001"
        full_form_name = f"{code_prefix} {clean_name}".strip()

        date_str = datetime.now().strftime("%d/%m/%Y")
        version_str = f"{form_version} ({date_str})" if "(" not in form_version else form_version

        form_data = {
            "id": f"form_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "code": code_prefix,
            "name": full_form_name,
            "short_name": clean_name,
            "version": version_str,
            "created_at": datetime.now().strftime("%Y-%m-%d"),
            "steps": steps
        }

        saved_form = self.repository.save_form(form_data)
        return saved_form
