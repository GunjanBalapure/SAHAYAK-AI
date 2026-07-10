import json
import os


class ScholarshipService:

    @staticmethod
    def load_database():
        base_path = os.path.dirname(os.path.dirname(__file__))
        file_path = os.path.join(base_path, "data", "scholarships.json")

        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def match_profile(profile):

        scholarships = ScholarshipService.load_database()

        matched = []

        for scholarship in scholarships:

            # Category Check
            if profile.get("category") not in scholarship["category"]:
                continue

            # Income Check
            if profile.get("annual_income", 0) > scholarship["max_income"]:
                continue

            # State Check
            if profile.get("domicile_state") != scholarship["state"]:
                continue

            # Minority Check
            if scholarship["minority"]:
                if not profile.get("minority", False):
                    continue

            # Disability Check
            if scholarship["disability"]:
                if not profile.get("disability", False):
                    continue

            matched.append(scholarship)

        return matched

    @staticmethod
    def build_plan(profile):

        matched = ScholarshipService.match_profile(profile)

        roadmap = []

        if not matched:
            roadmap.append(
                "No matching scholarships found. Please verify your profile."
            )
        else:
            roadmap.append(
                "Review all matched scholarship eligibility criteria."
            )
            roadmap.append(
                "Collect all required documents."
            )
            roadmap.append(
                "Submit applications before the deadline."
            )
            roadmap.append(
                "Track application status regularly."
            )

        return {
            "matched_scholarships": matched,
            "roadmap": roadmap,
        }