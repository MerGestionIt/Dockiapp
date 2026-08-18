import csv

class CSVParser:
    def parse(self, file_path):
        fields = []
        with open(file_path, "r", encoding="utf-8-sig", errors="ignore") as f:
            reader = csv.reader(f)
            row_idx = 1
            for row in reader:
                clean_cells = [cell.strip() for cell in row if cell.strip()]
                if not clean_cells:
                    continue

                row_text = " ".join(clean_cells)
                if any(kw in row_text.lower() for kw in ["declaracion", "jurada", "terminos"]):
                    fields.append({
                        "id": f"csv_field_{row_idx}",
                        "type": "terms_box",
                        "text": row_text
                    })
                elif len(clean_cells) >= 2:
                    label = clean_cells[0]
                    val = clean_cells[1]
                    if not label.endswith(":"):
                        label += ":"
                    fields.append({
                        "id": f"csv_field_{row_idx}",
                        "type": "input",
                        "label": label,
                        "placeholder": val if val else "XXXX",
                        "value": ""
                    })
                else:
                    label = clean_cells[0]
                    if not label.endswith(":"):
                        label += ":"
                    fields.append({
                        "id": f"csv_field_{row_idx}",
                        "type": "input",
                        "label": label,
                        "placeholder": "XXXX",
                        "value": ""
                    })
                row_idx += 1

        if not fields:
            fields.append({
                "id": "csv_default_1",
                "type": "input",
                "label": "Campo CSV 1:",
                "placeholder": "XXXX",
                "value": ""
            })
        return fields
