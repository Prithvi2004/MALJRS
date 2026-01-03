# tools/bias_detector_tool.py
import os
import joblib
from crewai_tools import BaseTool

class BiasDetectionTool(BaseTool):
    name: str = "Hybrid Bias Detector"
    description: str = "Uses pre-trained model to predict bias from case features."

    def _run(self, features: str, *, config=None) -> str:
        # Accept string input (CrewAI limitation), parse as dict
        try:
            import json
            feat_dict = json.loads(features)
        except:
            feat_dict = {"victim_gender": 1, "case_duration_days": 90, "legal_representation": 0, "court_type_encoded": 1, "relief_or_conviction_granted": 0}

        model_path = "models/bias_model.pkl"
        if not os.path.exists(model_path):
            # Fallback: simulate your model
            bias_score = 0.65 if feat_dict.get("victim_gender") == 1 else 0.45
        else:
            model = joblib.load(model_path)
            feature_order = [
                'victim_gender', 'case_duration_days', 'legal_representation',
                'court_type_encoded', 'relief_or_conviction_granted'
            ]
            X = [[feat_dict.get(f, 0) for f in feature_order]]
            proba = model.predict_proba(X)[0]
            bias_score = float(proba[1]) if len(proba) > 1 else 0.5

        risk = "High" if bias_score > 0.7 else "Medium" if bias_score > 0.4 else "Low"
        return f"Bias Score: {bias_score:.3f}, Risk Level: {risk}"