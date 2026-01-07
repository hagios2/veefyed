import random
from app.utils.logger import logger

class AnalysisService:
    @staticmethod
    def analyze_image(image_id: str):
        logger.info(f"Analyzing image: {image_id}")
        
        # Mock logic - deterministic based on image_id could be fancy,
        # but random is fine for this task as per requirements.
        # Let's make it slightly pseudo-random based on the first char of ID to be consistent-ish
        
        seed = ord(image_id[0]) if image_id else 0
        random.seed(seed)

        skin_types = ["Oily", "Dry", "Combination", "Normal"]
        issues_list = ["Hyperpigmentation", "Acne", "Wrinkles", "Redness", "Large Pores", "None"]
        
        selected_skin_type = random.choice(skin_types)
        # Select 1 to 3 issues
        selected_issues = random.sample(issues_list, k=random.randint(1, 3))
        if "None" in selected_issues:
            selected_issues = ["None"]
            
        confidence = round(random.uniform(0.70, 0.99), 2)

        return {
            "image_id": image_id,
            "skin_type": selected_skin_type,
            "issues": selected_issues,
            "confidence": confidence
        }
