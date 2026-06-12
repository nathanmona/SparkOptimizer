"""
Streamlit Application for Spark Code Analysis with AI Recommendations
"""

import streamlit as st
import json
from pathlib import Path
from src.llm import SparkCodeAnalyzer

def generate_text_report(report):
    """Generate a formatted text report from the analysis report"""
    lines = []
    
    # Header
    lines.append("=" * 80)
    lines.append("SPARK CODE ANALYSIS REPORT")
    lines.append("=" * 80)
    lines.append("")
    
    # Summary
    total_violations = report.get("total_violations", 0)
    lines.append(f"Total Violations Found: {total_violations}")
    lines.append("")
    
    # Violations by severity
    for severity in ["Critical", "High", "Medium", "Low"]:
        violations = report.get("violations_by_severity", {}).get(severity, [])
        if violations:
            lines.append(f"{severity.upper()} SEVERITY ({len(violations)} violations):")
            lines.append("-" * 50)
            for v in violations:
                lines.append(f"  [{v['rule_id']}] {v['name']}")
                lines.append(f"      Category: {v['category']}")
                lines.append(f"      Description: {v['description'][:100]}...")
                lines.append(f"      Recommendation: {v['recommendation'][:100]}...")
                lines.append("")
            lines.append("")
    
    # AI Recommendations
    lines.append("=" * 80)
    lines.append("AI-POWERED RECOMMENDATIONS:")
    lines.append("=" * 80)
    ai_recommendations = report.get("ai_recommendations", "")
    lines.append(ai_recommendations)
    lines.append("=" * 80)
    
    return "\n".join(lines)

# Page configuration
st.set_page_config(
    page_title="Spark Optimizer - Code Analyzer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .violation-critical {
        background-color: #ffebee;
        border-left: 4px solid #d32f2f;
        padding: 10px;
        margin: 10px 0;
        border-radius: 4px;
    }
    .violation-high {
        background-color: #fff3e0;
        border-left: 4px solid #f57c00;
        padding: 10px;
        margin: 10px 0;
        border-radius: 4px;
    }
    .violation-medium {
        background-color: #fff9c4;
        border-left: 4px solid #fbc02d;
        padding: 10px;
        margin: 10px 0;
        border-radius: 4px;
    }
    .violation-low {
        background-color: #e8f5e9;
        border-left: 4px solid #388e3c;
        padding: 10px;
        margin: 10px 0;
        border-radius: 4px;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("⚡ Spark Code Optimizer")
st.markdown("### AI-Powered Spark Code Analysis & Recommendations")

# Sidebar
with st.sidebar:
    st.header("📋 Options")
    analysis_mode = st.radio(
        "Mode d'analyse",
        ["📝 Coller du code", "📂 Charger un fichier", "📚 Exemple"],
        help="Choisissez comment fournir le code à analyser"
    )

# Main content area
tab1, tab2, tab3 = st.tabs(["🔍 Analyse", "📊 Rapport", "📚 Règles"])

# Initialize session state
if "analyzer" not in st.session_state:
    st.session_state.analyzer = SparkCodeAnalyzer(rules_file="rules/spark_rules.json")
if "report" not in st.session_state:
    st.session_state.report = None
if "code" not in st.session_state:
    st.session_state.code = ""

# TAB 1: Analysis
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Code Spark")
        
        # Input options
        if analysis_mode == "📝 Coller du code":
            code_input = st.text_area(
                "Entrez votre code Spark",
                height=400,
                placeholder="Collez votre code Spark ici...",
                key="code_input"
            )
            st.session_state.code = code_input
            
        elif analysis_mode == "📂 Charger un fichier":
            uploaded_file = st.file_uploader("Choisissez un fichier Python", type=["py"])
            if uploaded_file:
                st.session_state.code = uploaded_file.read().decode("utf-8")
                st.info(f"✅ Fichier chargé: {uploaded_file.name}")
                st.text_area("Code chargé", value=st.session_state.code, height=300, disabled=True)
        
        elif analysis_mode == "📚 Exemple":
            example_code = """from pyspark.sql import SparkSession
from pyspark.sql.functions import udf, col, sum as spark_sum

spark = SparkSession.builder.appName("TestApp").getOrCreate()

# Violation 1: Python UDF (très lent)
@udf
def expensive_computation(value):
    return value * value + 10

df1 = spark.read.csv("data1.csv", header=True)
df2 = spark.read.csv("data2.csv", header=True)

# Violation 2: Join sans optimisation
joined_df = df1.join(df2, "id")

# Violation 3: Cache excessif
joined_df.cache()

# Violation 4: Loop avec action Spark
for i in range(100):
    subset = df1.filter(col("id") == i)
    count = subset.count()  # À éviter!

# Violation 5: Collect sur données larges
results = joined_df.collect()"""
            
            st.session_state.code = example_code
            st.info("📚 Exemple de code avec violations")
            st.text_area("Exemple de code", value=example_code, height=300, disabled=True)
    
    with col2:
        st.subheader("🔧 Contrôles")
        
        analyze_button = st.button(
            "🚀 Analyser le Code",
            use_container_width=True,
            type="primary"
        )
        
        if analyze_button:
            if st.session_state.code.strip():
                with st.spinner("⏳ Analyse en cours..."):
                    try:
                        st.session_state.report = st.session_state.analyzer.analyze_and_report(
                            st.session_state.code
                        )
                        st.success("✅ Analyse terminée!")
                    except Exception as e:
                        st.error(f"❌ Erreur lors de l'analyse: {str(e)}")
            else:
                st.warning("⚠️ Veuillez entrer du code à analyser")

# TAB 2: Report
with tab2:
    if st.session_state.report:
        report = st.session_state.report
        
        # Summary metrics
        st.subheader("📊 Résumé de l'Analyse")
        col1, col2, col3, col4 = st.columns(4)
        
        total_violations = report.get("total_violations", 0)
        
        with col1:
            st.metric("Total Violations", total_violations)
        
        with col2:
            critical = len(report.get("violations_by_severity", {}).get("Critical", []))
            st.metric("🔴 Critical", critical)
        
        with col3:
            high = len(report.get("violations_by_severity", {}).get("High", []))
            st.metric("🟠 High", high)
        
        with col4:
            medium = len(report.get("violations_by_severity", {}).get("Medium", []))
            st.metric("🟡 Medium", medium)
        
        # Violations by severity
        st.subheader("🎯 Violations Détaillées")
        
        if total_violations > 0:
            for severity in ["Critical", "High", "Medium", "Low"]:
                violations = report.get("violations_by_severity", {}).get(severity, [])
                
                if violations:
                    severity_icon = {
                        "Critical": "🔴",
                        "High": "🟠",
                        "Medium": "🟡",
                        "Low": "🟢"
                    }.get(severity, "⚪")
                    
                    with st.expander(f"{severity_icon} {severity} Severity ({len(violations)})"):
                        for v in violations:
                            st.markdown(f"""
                            **[{v['rule_id']}] {v['name']}**
                            
                            - **Catégorie:** {v['category']}
                            - **Description:** {v['description']}
                            - **Recommandation:** {v['recommendation']}
                            - **Type Détection:** {v.get('detected_by', 'N/A')}
                            """)
                            st.divider()
        else:
            st.success("✅ Aucune violation majeure détectée!")
        
        # AI Recommendations
        st.subheader("🤖 Recommandations IA")
        
        with st.expander("Voir les recommandations complètes", expanded=True):
            ai_recommendations = report.get("ai_recommendations", "")
            if ai_recommendations:
                st.markdown(ai_recommendations)
            else:
                st.info("En attente de recommandations...")
        
        # Export options
        st.subheader("📥 Export")
        col1, col2 = st.columns(2)
        
        with col1:
            json_str = json.dumps(report, ensure_ascii=False, indent=2)
            st.download_button(
                label="📥 Télécharger JSON",
                data=json_str,
                file_name="spark_analysis_report.json",
                mime="application/json"
            )
        
        with col2:
            # Generate text report
            text_report = generate_text_report(report)
            st.download_button(
                label="📄 Télécharger Rapport TXT",
                data=text_report,
                file_name="spark_analysis_report.txt",
                mime="text/plain"
            )
    else:
        st.info("👈 Analysez du code Spark pour voir le rapport ici")

# TAB 3: Rules Reference
with tab3:
    st.subheader("📚 Règles d'Analyse Disponibles")
    
    analyzer = st.session_state.analyzer
    rules = analyzer.rules.get("rules", [])
    
    # Filter by category
    categories = sorted(set(r.get("category", "Other") for r in rules))
    selected_category = st.selectbox("Filtrer par catégorie", ["Toutes"] + categories)
    
    # Filter by severity
    severities = ["Toutes", "Critical", "High", "Medium", "Low"]
    selected_severity = st.selectbox("Filtrer par sévérité", severities)
    
    st.divider()
    
    # Display rules
    filtered_rules = rules
    
    if selected_category != "Toutes":
        filtered_rules = [r for r in filtered_rules if r.get("category") == selected_category]
    
    if selected_severity != "Toutes":
        filtered_rules = [r for r in filtered_rules if r.get("severity") == selected_severity]
    
    for rule in filtered_rules:
        severity = rule.get("severity", "N/A")
        severity_icon = {
            "Critical": "🔴",
            "High": "🟠",
            "Medium": "🟡",
            "Low": "🟢"
        }.get(severity, "⚪")
        
        with st.expander(f"{severity_icon} [{rule['id']}] {rule['name']}"):
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.markdown(f"""
                **Category:** {rule.get('category', 'N/A')}
                
                **Severity:** {rule.get('severity', 'N/A')}
                """)
            
            with col2:
                st.markdown(f"""
                **Description:**
                {rule.get('description', 'N/A')}
                """)
            
            st.markdown("---")
            st.markdown(f"**Recommendation:**\n{rule.get('recommendation', 'N/A')}")
            
            if rule.get("patterns"):
                st.markdown("**Detection Patterns:**")
                for pattern in rule["patterns"]:
                    st.code(pattern)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p>🚀 Spark Optimizer - Code Analysis with AI Recommendations</p>
    <p><small>Powered by Groq LLM</small></p>
</div>
""", unsafe_allow_html=True)


def generate_text_report(report):
    """Generate a text report from the analysis report"""
    lines = [
        "=" * 80,
        "SPARK CODE ANALYSIS REPORT",
        "=" * 80,
        f"\nTotal Violations: {report.get('total_violations', 0)}\n",
    ]
    
    for severity in ["Critical", "High", "Medium", "Low"]:
        violations = report.get("violations_by_severity", {}).get(severity, [])
        if violations:
            lines.append(f"\n{severity.upper()} SEVERITY ({len(violations)}):")
            lines.append("-" * 40)
            for v in violations:
                lines.append(f"  [{v['rule_id']}] {v['name']}")
                lines.append(f"      Category: {v['category']}")
                lines.append(f"      Description: {v['description']}")
                lines.append(f"      Recommendation: {v['recommendation']}")
                lines.append("")
    
    lines.append("\n" + "=" * 80)
    lines.append("AI-POWERED RECOMMENDATIONS:")
    lines.append("=" * 80)
    lines.append(report.get("ai_recommendations", "N/A"))
    
    return "\n".join(lines)
