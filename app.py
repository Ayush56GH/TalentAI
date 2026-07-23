from flask import Flask, render_template, request, jsonify
import os
from pathlib import Path

from langchain_services.chat_memory import memory
from langchain_core.messages import HumanMessage, AIMessage
from services.chat_context_service import ChatContextService
from config import (
    APP_NAME,
    APP_VERSION,
    UPLOAD_DIR,
    ALLOWED_RESUME_EXTENSIONS,
    ALLOWED_JD_EXTENSIONS,
    MAX_FILE_SIZE
)
from langchain_services.chain import chain
from database import get_all_candidates
from azure_blob import upload_resume_to_blob
from database import (

    insert_candidate,
    update_candidate_details,

    insert_job_description,
    update_job_description,
    get_all_job_descriptions,
    get_job_description_by_id

)
from langchain_services.chat_service import ChatService

from services.jd_service import JDService
from services.ranking_service import RankingService
from services.resume_service import ResumeService
from services.ai_processing_service import AIProcessingService


app = Flask(__name__, template_folder="templates", static_folder="static")

app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE
app.config["UPLOAD_FOLDER"] = UPLOAD_DIR

os.makedirs(UPLOAD_DIR, exist_ok=True)


# ---------------------------------------------------------
# Utility Function
# ---------------------------------------------------------

def process_upload(file, allowed_extensions, upload_type):
    """
    Generic upload function for Resume and Job Description.
    """

    if file is None:
        return {"error": "No file provided"}, 400

    if file.filename == "":
        return {"error": "No file selected"}, 400

    extension = Path(file.filename).suffix.lower()

    if extension not in allowed_extensions:
        return {
            "error": f"Invalid file type. Allowed: {', '.join(allowed_extensions)}"
        }, 400

    try:
        # ---------------------------------------------------------
        # Save file locally
        # ---------------------------------------------------------
        local_file_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(local_file_path)

        # ---------------------------------------------------------
        # Upload to Azure Blob Storage
        # ---------------------------------------------------------
        blob_url = upload_resume_to_blob(
            local_file_path=local_file_path,
            blob_name=file.filename
        )

        # ---------------------------------------------------------
        # Resume Processing
        # ---------------------------------------------------------
        if upload_type == "resume":

            # Insert metadata and get Candidate ID
            candidate_id = insert_candidate(
                filename=file.filename,
                blob_url=blob_url
            )

            if candidate_id is None:
                return {
                    "error": "Resume uploaded but failed to save metadata."
                }, 500

            # Parse Resume
            candidate = ResumeService.process_resume(local_file_path)

            # -------------------------
            # Prepare Experience
            # -------------------------
            experience = candidate.get("experience")

            experience = candidate.get("experience")

            if isinstance(experience, dict):
                experience = experience.get("total_years")

            # -------------------------
            # Prepare Education
            # -------------------------
            education = candidate.get("education")

            if isinstance(education, dict):
                education = education.get("degree")

            # -------------------------
            # Prepare Certifications
            # -------------------------
            certifications = candidate.get("certifications", [])

            # -------------------------
            # Update Candidate Details
            # -------------------------
            update_candidate_details(
                candidate_id=candidate_id,
                name=candidate.get("name"),
                email=candidate.get("email"),
                phone=candidate.get("phone"),
                skills=candidate.get("skills", []),
                experience=experience,
                education=education,
                certifications=certifications,
                parsed_text=candidate.get("parsed_text")
            )

        return {
            "message": f"{upload_type.capitalize()} uploaded successfully.",
            "filename": file.filename,
            "blob_url": blob_url
        }, 200

    except Exception as e:
        print(f"✗ {upload_type} Upload Error: {e}")

        return {
            "error": str(e)
        }, 500

# ---------------------------------------------------------
# Pages
# ---------------------------------------------------------

    return render_template("chat.html")

@app.route("/api/chat", methods=["POST"])
def api_chat():

    try:

        data = request.get_json()

        question = data["query"]

        context = ChatContextService.build_context()

        answer = chain.invoke({

            "question": question,

            "context": context,

            "history": memory.messages

        })

        memory.add_message(HumanMessage(content=question))
        memory.add_message(AIMessage(content=answer))

        return jsonify({

            "success": True,

            "answer": answer

        })

    except Exception as e:

        import traceback
        traceback.print_exc()

        return jsonify({

            "success": False,

            "error": str(e)

        }), 500
@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/upload")
def upload_page():
    return render_template("upload.html")


@app.route("/candidates")
def candidates_page():
    return render_template("candidates.html")




# ---------------------------------------------------------
# Resume Upload API
# ---------------------------------------------------------

@app.route("/api/upload-resume", methods=["POST"])
def upload_resume():

    file = request.files.get("file")

    response, status = process_upload(
        file=file,
        allowed_extensions=ALLOWED_RESUME_EXTENSIONS,
        upload_type="resume"
    )

    return jsonify(response), status


# ---------------------------------------------------------
# Job Description Upload API
# ---------------------------------------------------------

@app.route("/api/upload-jd", methods=["POST"])
def upload_jd():

    file = request.files.get("file")

    if file is None:
        return jsonify({"error": "No file uploaded"}), 400

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_JD_EXTENSIONS:
        return jsonify({
            "error": "Invalid file type"
        }), 400

    try:

        # -----------------------------
        # Save locally
        # -----------------------------

        local_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(local_path)

        # -----------------------------
        # Upload to Azure Blob
        # -----------------------------

        with open(local_path, "rb") as f:

            blob_url = upload_resume_to_blob(local_path , file.filename)

        # -----------------------------
        # Insert metadata
        # -----------------------------

        jd_id = insert_job_description(

            filename=file.filename,

            blob_url=blob_url

        )

        # -----------------------------
        # Parse JD
        # -----------------------------

        jd = JDService.process_jd(local_path)

        # -----------------------------
        # Update SQL
        # -----------------------------

        update_job_description(

            jd_id=jd_id,

            skills=jd["skills"],

            parsed_text=jd["parsed_text"]

        )

        return jsonify({

            "message": "Job Description uploaded successfully",

            "jd_id": jd_id,

            "blob_url": blob_url

        })

    except Exception as e:

        print(e)

        return jsonify({

            "error": str(e)

        }), 500

# ---------------------------------------------------------
# List Uploaded Files (Local Upload Folder)
# ---------------------------------------------------------

@app.route("/api/uploads", methods=["GET"])
def list_uploads():

    if not os.path.exists(UPLOAD_DIR):
        return jsonify({"files": []})

    files = []

    for filename in os.listdir(UPLOAD_DIR):

        filepath = os.path.join(UPLOAD_DIR, filename)

        if os.path.isfile(filepath):

            files.append({
                "name": filename,
                "size": os.path.getsize(filepath),
                "type": Path(filename).suffix.lower()
            })

    return jsonify({"files": files})

@app.route("/api/job-descriptions", methods=["GET"])
def get_job_descriptions():

    try:

        jds = get_all_job_descriptions()

        return jsonify(jds), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500
# ---------------------------------------------------------
# Delete Local File
# ---------------------------------------------------------

@app.route("/api/uploads/<filename>", methods=["DELETE"])
def delete_upload(filename):

    filepath = os.path.join(UPLOAD_DIR, filename)

    if not os.path.exists(filepath):
        return jsonify({"error": "File not found"}), 404

    try:
        os.remove(filepath)

        return jsonify({
            "message": "File deleted successfully."
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


# ---------------------------------------------------------
# Health Check
# ---------------------------------------------------------

@app.route("/api/health")
def health():

    return jsonify({
        "status": "healthy",
        "application": APP_NAME,
        "version": APP_VERSION
    })


# ---------------------------------------------------------
# Error Handlers
# ---------------------------------------------------------

@app.errorhandler(413)
def file_too_large(error):

    max_size = MAX_FILE_SIZE / (1024 * 1024)

    return jsonify({
        "error": f"Maximum file size is {max_size:.0f} MB."
    }), 413


@app.errorhandler(404)
def not_found(error):

    return jsonify({
        "error": "Resource not found."
    }), 404


@app.errorhandler(500)
def internal_error(error):

    return jsonify({
        "error": "Internal server error."
    }), 500

@app.route("/api/candidates", methods=["GET"])
def get_candidates():

    try:

        candidates = get_all_candidates()

        return jsonify(candidates), 200

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500
@app.route("/api/process/<int:candidate_id>", methods=["POST"])
def process_resume(candidate_id):
    result = AIProcessingService.process(candidate_id)
    return jsonify(result)
@app.route("/api/rank-candidates/<int:jd_id>", methods=["GET"])
def rank_candidates(jd_id):

    try:

        jd = get_job_description_by_id(jd_id)

        if jd is None:

            return jsonify({

                "error": "Job Description not found"

            }), 404

        candidates = get_all_candidates()

        jd_data = {

            "skills": []

        }

        if jd["Skills"]:

            jd_data["skills"] = [

                skill.strip()

                for skill in jd["Skills"].split(",")

            ]

        ranked = RankingService.rank_candidates(

            candidates,

            jd_data

        )

        return jsonify(ranked), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500



@app.route("/chat")
def chat_page():
    return render_template("/chat.html")


# ---------------------------------------------------------
# Run Flask
# ---------------------------------------------------------

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )