import os
import csv
import openpyxl
from layers.data_storage.skill_repository import SkillRepository

class SkillsEngine:
    """
    Motor de gestión e importación de Skills desde archivos XLSX y CSV.
    """
    def __init__(self):
        self.repository = SkillRepository()

    def import_skills_from_excel(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()
        imported_skills = []

        if ext in [".xlsx", ".xls"]:
            wb = openpyxl.load_workbook(file_path, data_only=True)
            sheet = wb.active
            rows = list(sheet.iter_rows(values_only=True))
            if not rows:
                return []

            headers = [str(cell).strip().lower() if cell is not None else "" for cell in rows[0]]
            
            # Identificar índices de columnas
            name_idx = next((i for i, h in enumerate(headers) if "nombre" in h or "name" in h or "skill" in h), 0)
            code_idx = next((i for i, h in enumerate(headers) if "codigo" in h or "code" in h), -1)
            desc_idx = next((i for i, h in enumerate(headers) if "desc" in h), -1)
            cat_idx = next((i for i, h in enumerate(headers) if "cat" in h), -1)

            for row in rows[1:]:
                if not any(row):
                    continue
                name_val = str(row[name_idx]).strip() if name_idx < len(row) and row[name_idx] is not None else "Skill Excel"
                code_val = str(row[code_idx]).strip() if code_idx != -1 and code_idx < len(row) and row[code_idx] is not None else "SK-XLSX"
                desc_val = str(row[desc_idx]).strip() if desc_idx != -1 and desc_idx < len(row) and row[desc_idx] is not None else "Skill importada desde XLSX."
                cat_val = str(row[cat_idx]).strip() if cat_idx != -1 and cat_idx < len(row) and row[cat_idx] is not None else "General"

                skill_data = {
                    "code": code_val,
                    "name": name_val,
                    "description": desc_val,
                    "category": cat_val,
                    "image_url": None
                }
                saved = self.repository.save_skill(skill_data)
                imported_skills.append(saved)
            return imported_skills

        elif ext == ".csv":
            with open(file_path, "r", encoding="utf-8-sig", errors="ignore") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = row.get("Nombre") or row.get("Name") or "Skill CSV"
                    code = row.get("Codigo") or row.get("Code") or "SK-CSV"
                    desc = row.get("Descripcion") or row.get("Description") or "Skill importada."
                    category = row.get("Categoria") or row.get("Category") or "General"

                    skill_data = {
                        "code": code.strip(),
                        "name": name.strip(),
                        "description": desc.strip(),
                        "category": category.strip(),
                        "image_url": None
                    }
                    saved = self.repository.save_skill(skill_data)
                    imported_skills.append(saved)
            return imported_skills

        return []
