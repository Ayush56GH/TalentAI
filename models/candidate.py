from sqlalchemy import Column, Integer, String, Text

from database import Base


class Candidate(Base):
    __tablename__ = "Candidates"

    CandidateID = Column(Integer, primary_key=True)

    FullName = Column(String)
    EmailID = Column(String)
    Phone = Column(String)

    ResumeFILENAME = Column(String)
    ResumeFILEURL = Column(String)

    Skills = Column(Text)
    Experience = Column(String)

    CurrentRole = Column(String)
    HighestEducation = Column(String)

    ProcessingStatus = Column(String)

    ParsedText = Column(Text)

    Certifications = Column(String)