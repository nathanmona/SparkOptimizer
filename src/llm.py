from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import os
import json
import re
from typing import List, Dict, Tuple

load_dotenv()

llm = ChatGroq(
    model="groq/compound",
    temperature=0.7,
    api_key=os.getenv("GROQ_API_KEY")
)


class SparkCodeAnalyzer:
    """Analyzes Spark code for performance and quality issues"""
    
    def __init__(self, rules_file: str = "rules/spark_rules.json"):
        self.rules_file = rules_file
        self.rules = self.load_rules()
        self.detected_violations = []
        
    def load_rules(self) -> Dict:
        """Load Spark rules from JSON file"""
        try:
            with open(self.rules_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: {self.rules_file} not found")
            return {"rules": []}
    
    def detect_violations(self, spark_code: str) -> List[Dict]:
        """Detect Spark code violations against rules"""
        violations = []
        
        for rule in self.rules.get("rules", []):
            rule_id = rule.get("id")
            patterns = rule.get("patterns", [])
            keywords = rule.get("detection", {}).get("keywords", [])
            
            # Check patterns
            for pattern in patterns:
                try:
                    if re.search(pattern, spark_code, re.IGNORECASE):
                        violations.append({
                            "rule_id": rule_id,
                            "name": rule.get("name"),
                            "category": rule.get("category"),
                            "severity": rule.get("severity"),
                            "description": rule.get("description"),
                            "recommendation": rule.get("recommendation"),
                            "detected_by": "pattern"
                        })
                        break
                except re.error:
                    continue
            
            # Check keywords
            for keyword in keywords:
                if keyword in spark_code:
                    if not any(v["rule_id"] == rule_id for v in violations):
                        violations.append({
                            "rule_id": rule_id,
                            "name": rule.get("name"),
                            "category": rule.get("category"),
                            "severity": rule.get("severity"),
                            "description": rule.get("description"),
                            "recommendation": rule.get("recommendation"),
                            "detected_by": "keyword"
                        })
        
        self.detected_violations = violations
        return violations
    
    def get_ai_recommendations(self, spark_code: str) -> str:
        """Use LLM to generate detailed AI-powered recommendations"""
        
        violations = self.detect_violations(spark_code)
        
        # Limit violations list to top 5 most severe
        sorted_violations = sorted(
            violations, 
            key=lambda v: {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}.get(v['severity'], 0),
            reverse=True
        )[:5]
        
        violations_text = "\n".join([
            f"- {v['name']} ({v['severity']})"
            for v in sorted_violations
        ])
        
        prompt = PromptTemplate(
            input_variables=["violations"],
            template="""Vous êtes expert Spark. Recommandez des optimisations pour ces violations:

{violations}

Répondez en Français, concis et avec exemples de code."""
        )
        
        chain = prompt | llm
        response = chain.invoke({
            "violations": violations_text or "Aucune violation"
        })
        
        return response.content
    
    def analyze_and_report(self, spark_code: str) -> Dict:
        """Complete analysis with violations and AI recommendations"""
        
        violations = self.detect_violations(spark_code)
        
        # Group violations by severity
        violations_by_severity = {}
        for violation in violations:
            severity = violation["severity"]
            if severity not in violations_by_severity:
                violations_by_severity[severity] = []
            violations_by_severity[severity].append(violation)
        
        # Get AI recommendations
        ai_recommendations = self.get_ai_recommendations(spark_code)
        
        report = {
            "total_violations": len(violations),
            "violations_by_severity": violations_by_severity,
            "violations": violations,
            "ai_recommendations": ai_recommendations
        }
        
        return report
    
    def print_report(self, report: Dict) -> None:
        """Print formatted analysis report"""
        print("\n" + "="*80)
        print("SPARK CODE ANALYSIS REPORT")
        print("="*80)
        
        print(f"\nTotal Violations Found: {report['total_violations']}\n")
        
        for severity in ["Critical", "High", "Medium", "Low"]:
            violations = report['violations_by_severity'].get(severity, [])
            if violations:
                print(f"\n{severity.upper()} SEVERITY ({len(violations)}):")
                print("-" * 40)
                for v in violations:
                    print(f"  [{v['rule_id']}] {v['name']}")
                    print(f"      Category: {v['category']}")
                    print(f"      Desc: {v['description'][:60]}...")
        
        print("\n" + "="*80)
        print("AI-POWERED RECOMMENDATIONS:")
        print("="*80)
        print(report['ai_recommendations'])
        print("="*80 + "\n")


# Utility function
def analyze_spark_code(code: str) -> Dict:
    """Quick function to analyze Spark code"""
    analyzer = SparkCodeAnalyzer()
    return analyzer.analyze_and_report(code)
