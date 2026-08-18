import os
from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from werkzeug.utils import secure_filename
from layers.business_logic.digitizer_service import DigitizerService
from layers.data_storage.config_repository import ConfigRepository

digitize_bp = Blueprint("digitize", __name__)
digitizer_service = DigitizerService()
config_repo = ConfigRepository()

ALLOWED_EXTENSIONS = {".xlsx", ".xls", ".csv", ".docx", ".doc", ".pdf"}

@digitize_bp.route("/digitize", methods=["GET", "POST"])
def digitize_form():
    config = config_repo.get_config()

    if request.method == "POST":
        file = request.files.get("form_file")
        form_name = request.form.get("form_name", "").strip()
        form_version = request.form.get("form_version", "").strip()

        if not file or file.filename == "":
            return render_template("digitize.html", config=config, error="Por favor seleccione un archivo del explorador.")

        ext = os.path.splitext(file.filename)[1].lower()
        if ext not in ALLOWED_EXTENSIONS:
            return render_template("digitize.html", config=config, error=f"Formato de archivo no soportado ({ext}). Formatos permitidos: xlsx, csv, docx, pdf.")

        filename = secure_filename(file.filename)
        uploads_dir = os.path.join(current_app.root_path, "storage", "uploads")
        os.makedirs(uploads_dir, exist_ok=True)
        file_path = os.path.join(uploads_dir, filename)
        file.save(file_path)

        if not form_name:
            form_name = os.path.splitext(filename)[0]
        if not form_version:
            form_version = "01.0001"

        try:
            raw_fields = digitizer_service.parse_file_fields(file_path)
            session["digitize_draft"] = {
                "form_name": form_name,
                "form_version": form_version,
                "fields": raw_fields
            }
            return redirect(url_for("digitize.digitize_review"))
        except Exception as e:
            return render_template("digitize.html", config=config, error=f"Error al digitalizar el archivo: {str(e)}")

    return render_template("digitize.html", config=config, error=None)

@digitize_bp.route("/digitize/review", methods=["GET", "POST"])
def digitize_review():
    config = config_repo.get_config()
    draft = session.get("digitize_draft")

    if not draft:
        return redirect(url_for("main.index"))

    if request.method == "POST":
        action = request.form.get("action")

        if action == "confirm":
            # Guardar el nuevo formulario digitalizado definitivamente con los campos aceptados
            saved_form = digitizer_service.save_final_digitized_form(
                draft.get("form_name", "Nuevo Formulario"),
                draft.get("form_version", "01.0001"),
                draft.get("fields", [])
            )
            session.pop("digitize_draft", None)
            return redirect(url_for("main.index"))

        elif action == "cancel":
            session.pop("digitize_draft", None)
            return redirect(url_for("main.index"))

    return render_template("digitize_review.html", draft=draft, config=config)

@digitize_bp.route("/digitize/reject-field/<field_id>")
def reject_field(field_id):
    draft = session.get("digitize_draft")
    if draft:
        draft["fields"] = [f for f in draft.get("fields", []) if f.get("id") != field_id]
        session["digitize_draft"] = draft
        session.modified = True
    return redirect(url_for("digitize.digitize_review"))
