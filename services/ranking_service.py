"""
Candidate Ranking Service
"""

from matcher.skill_matcher import SkillMatcher


class RankingService:

    @staticmethod
    def rank_candidates(candidates, jd):

        ranked = []

        jd_skills = jd["skills"]

        for candidate in candidates:

            candidate_skills = []

            if candidate.get("Skills"):

                candidate_skills = [

                    skill.strip()

                    for skill in candidate["Skills"].split(",")

                ]

            result = SkillMatcher.match(

                candidate_skills,

                jd_skills

            )

            candidate["MatchScore"] = result["match_score"]

            candidate["MatchedSkills"] = result["matched_skills"]

            candidate["MissingSkills"] = result["missing_skills"]

            ranked.append(candidate)

        ranked.sort(

            key=lambda x: x["MatchScore"],

            reverse=True

        )

        return ranked