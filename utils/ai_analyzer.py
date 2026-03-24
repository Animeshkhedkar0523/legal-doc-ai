"""AI analysis utilities using Google Gemini API"""
import google.generativeai as genai
from typing import Dict, List, Optional
import json
import os

class AIAnalyzer:
    """Handles AI-powered analysis of legal documents"""
    
    def __init__(self, api_key: str, model_name: str = "gemini-1.5-flash"):
        """Initialize AI analyzer with Gemini API"""
        self.api_key = api_key
        self.model_name = model_name
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)
    
    def generate_summary(self, document_text: str) -> Dict[str, str]:
        """Generate structured summary of legal document"""
        try:
            prompt = f"""Analyze this legal document and provide a comprehensive summary:

{document_text[:50000]}  # Limit input

Please provide your response in the following JSON format:
{{
    "one_line_summary": "Brief 1-2 sentence overview",
    "key_clause_names": ["clause1", "clause2", "clause3"],
    "plain_language_summary": "Detailed plain language explanation of what this document means",
    "critical_deadlines": "Any important dates or deadlines mentioned",
    "party_obligations": "What each party is required to do"
}}"""

            response = self.model.generate_content(prompt)
            response_text = response.text
            
            # Try to parse JSON response
            try:
                # Extract JSON from response
                json_start = response_text.find('{')
                json_end = response_text.rfind('}') + 1
                if json_start != -1 and json_end > json_start:
                    json_str = response_text[json_start:json_end]
                    return json.loads(json_str)
            except (json.JSONDecodeError, ValueError):
                pass
            
            # Return structured response even if JSON parsing fails
            return {
                "one_line_summary": response_text[:200],
                "key_clause_names": [],
                "plain_language_summary": response_text,
                "critical_deadlines": "Not specified",
                "party_obligations": "See detailed summary"
            }
            
        except Exception as e:
            return {
                "error": str(e),
                "one_line_summary": "Error generating summary",
                "plain_language_summary": f"Failed to analyze document: {str(e)}"
            }
    
    def analyze_risks(self, document_text: str) -> Dict[str, any]:
        """Identify potential risks and unfavorable clauses"""
        try:
            prompt = f"""Analyze this legal document for potential risks and unfavorable clauses:

{document_text[:50000]}

Identify and explain:
1. Hidden fees or charges
2. Unfair clauses that favor one party
3. Ambiguous or confusing terms
4. Potential penalties or obligations
5. Risk level assessment

Format as JSON:
{{
    "identified_risks": [
        {{"risk": "description", "severity": "high/medium/low", "explanation": "why this matters"}},
    ],
    "unfair_clauses": ["clause description 1", "clause description 2"],
    "ambiguous_terms": ["term1", "term2"],
    "overall_risk_assessment": "high/medium/low",
    "recommendations": ["recommendation1", "recommendation2"]
}}"""

            response = self.model.generate_content(prompt)
            response_text = response.text
            
            try:
                json_start = response_text.find('{')
                json_end = response_text.rfind('}') + 1
                if json_start != -1 and json_end > json_start:
                    json_str = response_text[json_start:json_end]
                    return json.loads(json_str)
            except (json.JSONDecodeError, ValueError):
                pass
            
            return {
                "analysis": response_text,
                "identified_risks": [],
                "overall_risk_assessment": "unknown",
                "recommendations": ["Review with legal professional"]
            }
            
        except Exception as e:
            return {"error": str(e), "identified_risks": []}
    
    def explain_terms(self, document_text: str, specific_terms: Optional[List[str]] = None) -> Dict[str, str]:
        """Provide plain language explanations of legal terms"""
        try:
            terms_str = ", ".join(specific_terms) if specific_terms else "all major terms"
            
            prompt = f"""Explain these legal terms from the document in simple, plain language:

Document excerpt:
{document_text[:30000]}

IMPORTANT: Explain {terms_str} in a way that an average person can understand.

Format as JSON with term explanations:
{{
    "term_explanations": {{
        "term1": "simple explanation",
        "term2": "simple explanation"
    }},
    "common_mistakes_to_avoid": ["mistake1", "mistake2"],
    "key_questions_to_ask": ["question1", "question2"]
}}"""

            response = self.model.generate_content(prompt)
            response_text = response.text
            
            try:
                json_start = response_text.find('{')
                json_end = response_text.rfind('}') + 1
                if json_start != -1 and json_end > json_start:
                    json_str = response_text[json_start:json_end]
                    return json.loads(json_str)
            except (json.JSONDecodeError, ValueError):
                pass
            
            return {"term_explanations": {}, "explanation": response_text}
            
        except Exception as e:
            return {"error": str(e)}
    
    def answer_question(self, document_text: str, question: str) -> str:
        """Answer specific questions about the document"""
        try:
            prompt = f"""Based on this legal document, answer the following question:

Document:
{document_text[:50000]}

Question: {question}

Provide a clear, accurate answer based only on the document content. If the answer is not in the document, say so clearly."""

            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"Error answering question: {str(e)}"
    
    def generate_action_items(self, document_text: str) -> List[Dict[str, str]]:
        """Generate actionable items for the user"""
        try:
            prompt = f"""Based on this legal document, generate a list of action items the user should take:

{document_text[:50000]}

Format as JSON:
{{
    "action_items": [
        {{"action": "description", "priority": "high/medium/low", "deadline": "if applicable"}},
    ]
}}"""

            response = self.model.generate_content(prompt)
            response_text = response.text
            
            try:
                json_start = response_text.find('{')
                json_end = response_text.rfind('}') + 1
                if json_start != -1 and json_end > json_start:
                    json_str = response_text[json_start:json_end]
                    return json.loads(json_str).get("action_items", [])
            except (json.JSONDecodeError, ValueError):
                pass
            
            return []
            
        except Exception as e:
            return [{"error": str(e), "action": "Contact support"}]
