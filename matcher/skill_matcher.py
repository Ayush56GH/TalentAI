"""
Skill Matching Engine

Compares candidate skills with Job Description skills.
"""


class SkillMatcher:

    @staticmethod
    def match(candidate_skills, jd_skills):

        candidate_set = {
            skill.strip().lower()
            for skill in candidate_skills
        }

        jd_set = {
            skill.strip().lower()
            for skill in jd_skills
        }

        matched = sorted(candidate_set.intersection(jd_set))

        missing = sorted(jd_set - candidate_set)

        if len(jd_set) == 0:
            score = 0
        else:
            score = round(
                (len(matched) / len(jd_set)) * 100,
                2
            )

        return {

            "matched_skills": matched,

            "missing_skills": missing,

            "match_score": score

        }