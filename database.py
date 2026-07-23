import os
import pyodbc

from dotenv import load_dotenv
from sqlalchemy import text , create_engine

load_dotenv()
from urllib.parse import quote_plus

def get_candidate_context():

    query = text("""
        SELECT
            CandidateID,
            FullName,
            Skills,
            Experience,
            HighestEducation,
            Certifications,
            CurrentRole
        FROM Candidates
        WHERE ProcessingStatus = 'Completed'
    """)

    with engine.begin() as conn:

        result = conn.execute(query)

        context = ""

        for row in result.mappings():

            context += f"""
Candidate ID: {row['CandidateID']}
Name: {row['FullName']}
Skills: {row['Skills']}
Experience: {row['Experience']}
Education: {row['HighestEducation']}
Certification: {row['Certifications']}
Current Role: {row['CurrentRole']}

----------------------------------------
"""

        return context
def update_candidate_details(
    candidate_id,
    name,
    email,
    phone,
    skills,
    education,
    experience,
    certifications,
    parsed_text=None
):
    query = text("""
        UPDATE Candidates
        SET
            FullName = :name,
            EmailID = :email,
            Phone = :phone,
            Skills = :skills,
            Certifications = :certifications,
            HighestEducation = :education,
            Experience = :experience,
            Fileupdatedat = GETDATE(),
            ProcessingStatus = 'Completed'
        WHERE CandidateID = :candidate_id
    """)

    with engine.begin() as conn:
        conn.execute(
            query,
            {
                "candidate_id": candidate_id,
                "name": name,
                "email": email,
                "phone": phone,
                "skills": ", ".join(skills),
                "experience": experience,
                "education": education,
                "certifications": ", ".join(certifications),
            }
        )

server = os.getenv("SQL_SERVER")
database = os.getenv("SQL_DATABASE")
username = os.getenv("SQL_USERNAME")
password = quote_plus(os.getenv("SQL_PASSWORD"))
connection_string = (
    f"mssql+pyodbc://{username}:{password}@"
    f"{server}/{database}"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&Encrypt=yes"
    "&TrustServerCertificate=no"
)

engine = create_engine(connection_string)


def insert_candidate(filename, blob_url):
    try:
        with engine.begin() as conn:

            result = conn.execute(
                text("""
                    INSERT INTO Candidates
                    (
                        ResumeFileName,
                        ResumeFileURL,
                        ProcessingStatus
                    )
                    OUTPUT INSERTED.CandidateID
                    VALUES
                    (
                        :filename,
                        :blob_url,
                        'Uploaded'
                    )
                """),
                {
                    "filename": filename,
                    "blob_url": blob_url
                }
            )

            candidate_id = result.scalar()

        print(f"✅ Candidate inserted successfully (ID: {candidate_id})")

        return candidate_id

    except Exception as e:
        print("========== SQL ERROR ==========")
        print(type(e))
        print(e)
        print("===============================")

        return None
def get_all_candidates():

    query = text("""
        SELECT
            CandidateID,
            FullName,
            EmailID,
            Phone,
            Skills,
            Experience,
            HighestEducation,
            Certifications,
            ProcessingStatus,
            ResumeFileName,
            FileUploadedAt
        FROM Candidates
        ORDER BY FileUploadedAt DESC
    """)

    with engine.begin() as conn:

        result = conn.execute(query)

        candidates = []

        for row in result.mappings():

            candidates.append(dict(row))

        return candidates
def insert_job_description(filename, blob_url):

    query = text("""

        INSERT INTO JobDescriptions
        (
            FileName,
            BlobURL
        )

        OUTPUT INSERTED.JDID

        VALUES
        (
            :filename,
            :blob_url
        )

    """)

    with engine.begin() as conn:

        jd_id = conn.execute(

            query,

            {
                "filename": filename,
                "blob_url": blob_url
            }

        ).scalar()

    return jd_id
def update_job_description(
        jd_id,
        skills,
        parsed_text
):

    query = text("""

        UPDATE JobDescriptions

        SET

            Skills = :skills,

            ParsedText = :parsed_text

        WHERE JDID = :jd_id

    """)

    with engine.begin() as conn:

        conn.execute(

            query,

            {

                "jd_id": jd_id,

                "skills": ", ".join(skills),

                "parsed_text": parsed_text

            }

        )
    pass
def get_all_job_descriptions():

    query = text("""

        SELECT

            JDID,
            FileName,
            BlobURL,
            Skills,
            UploadedAt

        FROM JobDescriptions

        ORDER BY UploadedAt DESC

    """)

    with engine.begin() as conn:

        result = conn.execute(query)

        return [

            dict(row._mapping)

            for row in result

        ]


def get_job_description_by_id(jd_id):

    query = text("""

        SELECT *

        FROM JobDescriptions

        WHERE JDID = :jd_id

    """)

    with engine.begin() as conn:

        result = conn.execute(

            query,

            {

                "jd_id": jd_id

            }

        ).first()

        if result is None:
            return None

        return dict(result._mapping)

def get_candidate_by_id(candidate_id):
    """
    Fetch one candidate by ID.
    """

    with engine.connect() as connection:

        query = text("""
            SELECT *
            FROM Candidates
            WHERE CandidateID = :candidate_id
        """)

        result = connection.execute(
            query,
            {"candidate_id": candidate_id}
        )

        row = result.fetchone()

        if row is None:
            return None

        return dict(row._mapping)