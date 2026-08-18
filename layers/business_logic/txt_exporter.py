from datetime import datetime

class TXTExporter:
    """
    Servicio de generación del archivo TXT formateado con las respuestas del formulario completado.
    """
    def export(self, form_data, responses_data):
        lines = []
        lines.append("==================================================")
        lines.append(f"FORMULARIO DIGITALIZADO: {form_data.get('name', 'Formulario')}")
        lines.append(f"Versión: {form_data.get('version', '1.0')}")
        lines.append(f"Fecha de Completado: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        lines.append("==================================================\n")

        for step in form_data.get("steps", []):
            lines.append(f"--- {step.get('title', 'Sección')} ---")
            for field in step.get("fields", []):
                field_id = field.get("id")
                field_type = field.get("type")
                field_label = field.get("label", field.get("text", "Campo"))

                if field_type == "input":
                    val = responses_data.get(field_id, "")
                    lines.append(f"  * {field_label} {val}")
                elif field_type == "address_verify":
                    is_correct = responses_data.get(f"{field_id}_correct")
                    new_addr = responses_data.get(f"{field_id}_new_address", "")
                    addr_val = field.get("address", "")
                    lines.append(f"  * {field_label}")
                    lines.append(f"    - Dirección Registrada: {addr_val}")
                    lines.append(f"    - ¿Es Correcto?: {'Sí' if is_correct == 'yes' else 'No' if is_correct == 'no' else 'Sin especificar'}")
                    if is_correct == 'no' and new_addr:
                        lines.append(f"    - Nueva Dirección: {new_addr}")
                elif field_type == "check_options":
                    is_checked = responses_data.get(f"{field_id}_checked")
                    lines.append(f"  * {field_label}")
                    lines.append(f"    - Selección: {'Sí (Aceptado)' if is_checked == 'yes' else 'No (Rechazado)' if is_checked == 'no' else 'Sin seleccionar'}")
                elif field_type == "terms_header":
                    lines.append(f"  [TÍTULO DE TÉRMINOS] {field_label}")
                elif field_type == "terms_box":
                    lines.append(f"  [TÉRMINOS / DECLARACIÓN] {field.get('text', '')[:100]}...")
            lines.append("")

        lines.append("==================================================")
        lines.append("Estado de Aceptación: CONFIRMADO Y ACEPADO")
        lines.append("==================================================")

        return "\n".join(lines)
