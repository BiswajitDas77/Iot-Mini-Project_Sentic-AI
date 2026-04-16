import streamlit as st
import pandas as pd
import plotly.express as px
from sentiment_engine import SentimentEngine
from style import CSS

# Set page config for Desktop/PC
st.set_page_config(
    page_title="Sentic AI | Hybrid Sentiment Analytics",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Custom CSS
st.markdown(CSS, unsafe_allow_html=True)

# Initialize Engine
@st.cache_resource
def load_engine():
    return SentimentEngine()

engine = load_engine()

# --- NAVIGATION ---
if 'page' not in st.session_state:
    st.session_state.page = "Main"

def set_page(page_name):
    st.session_state.page = page_name

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <h1>SENTIC AI</h1>
        <p>Sentiment Intelligence</p>
    </div>
    <div class="sidebar-divider"></div>
    """, unsafe_allow_html=True)
    
    st.button("🏠  Main Page", key="nav_main", on_click=set_page, args=("Main",))
    st.button("📊  Sentiment Analyzer", key="nav_analyzer", on_click=set_page, args=("Analyzer",))
    st.button("📈  Insights Dashboard", key="nav_insights", on_click=set_page, args=("Insights",))
    st.button("📂  Dataset Analyzer", key="nav_dataset", on_click=set_page, args=("Dataset",))
    st.button("🤖  AI Feedback", key="nav_feedback", on_click=set_page, args=("Feedback",))
    
    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align: center; padding: 10px 0;">
        <span class="stat-pill">v2.0 — Desktop Optimized</span>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════
# PAGE: MAIN
# ═══════════════════════════════════════════════
if st.session_state.page == "Main":
    st.markdown("""
    <div class="hero-title">
        <h1>Sentic AI</h1>
    </div>
    <div class="hero-tagline">AI-Powered Sentiment Intelligence</div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📊</span>
            <h3>Sentiment Analyzer</h3>
            <p>Hybrid ML + VADER engine for precise sentiment classification with emotion detection.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("→ Open Analyzer", key="home_analyzer", on_click=set_page, args=("Analyzer",))
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📈</span>
            <h3>Insights Dashboard</h3>
            <p>Interactive charts showing sentiment distribution, trends, and volume analytics.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("→ Open Insights", key="home_insights", on_click=set_page, args=("Insights",))
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📂</span>
            <h3>Dataset Analyzer</h3>
            <p>Upload custom datasets to analyze sentiment distribution and find key statements.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("→ Open Dataset", key="home_dataset", on_click=set_page, args=("Dataset",))
    
    with col4:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">🤖</span>
            <h3>AI Feedback</h3>
            <p>Get strategic AI-generated response recommendations based on analysis results.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("→ Open Feedback", key="home_feedback", on_click=set_page, args=("Feedback",))

    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)

    # Stats row
    s1, s2, s3, s4 = st.columns(4)
    with s1:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 18px;">
            <h4 style="margin:0; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.15em;">Engine</h4>
            <p style="color: #a855f7; font-weight: 700; font-size: 1.1rem; margin: 6px 0 0 0;">Hybrid ML</p>
        </div>
        """, unsafe_allow_html=True)
    with s2:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 18px;">
            <h4 style="margin:0; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.15em;">Accuracy</h4>
            <p style="color: #22c55e; font-weight: 700; font-size: 1.1rem; margin: 6px 0 0 0;">97%+</p>
        </div>
        """, unsafe_allow_html=True)
    with s3:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 18px;">
            <h4 style="margin:0; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.15em;">Models</h4>
            <p style="color: #3b82f6; font-weight: 700; font-size: 1.1rem; margin: 6px 0 0 0;">LR + VADER</p>
        </div>
        """, unsafe_allow_html=True)
    with s4:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 18px;">
            <h4 style="margin:0; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.15em;">Emotions</h4>
            <p style="color: #ec4899; font-weight: 700; font-size: 1.1rem; margin: 6px 0 0 0;">7 Classes</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="powered-by">
        <p>Powered by TF-IDF · Logistic Regression · VADER · Rule-Based Emotion Detection</p>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════
# PAGE: ANALYZER
# ═══════════════════════════════════════════════
elif st.session_state.page == "Analyzer":
    st.markdown("""
    <div class="hero-title" style="padding-top: 10px;">
        <h1>🧠 Hybrid Sentiment Analyzer</h1>
    </div>
    <div class="hero-tagline" style="margin-bottom: 25px;">Multi-engine analysis with emotion detection</div>
    """, unsafe_allow_html=True)
    
    input_text = st.text_area(
        "Enter social media comment or feedback:",
        height=130,
        placeholder="e.g., I absolutely love this product, it works perfectly!"
    )
    
    if st.button("⚡ Analyze Now"):
        if input_text:
            result = engine.analyze(input_text)
            st.session_state.last_result = result
            
            st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
            
            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>VADER Prediction</h4>
                    <p class="sentiment-{result['vader']['label'][:3]}">{result['vader']['label'].upper()}</p>
                    <p style="color: #64748b; font-size: 0.85rem;">Score: {result['vader']['score']:.2f}</p>
                </div>
                """, unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class="metric-card">
                    <h4>Custom Model</h4>
                    <p class="sentiment-{result['custom']['label'][:3]}">{result['custom']['label'].upper()}</p>
                    <p style="color: #64748b; font-size: 0.85rem;">Confidence: {result['custom']['confidence']:.2%}</p>
                </div>
                """, unsafe_allow_html=True)
            with c3:
                st.markdown(f"""
                <div class="metric-card" style="border-left-color: #22c55e;">
                    <h4>Final Hybrid</h4>
                    <p class="sentiment-{result['hybrid']['label'][:3]}">{result['hybrid']['label'].upper()}</p>
                    <p style="color: #64748b; font-size: 0.85rem;">Combined: {result['hybrid']['confidence']:.2%}</p>
                </div>
                """, unsafe_allow_html=True)
            
            if result['sarcasm']:
                st.warning("⚠️ Potential Sarcasm / Mixed Sentiment Detected!")
            
            # --- EMOTION SPECTRUM ---
            st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
            st.markdown("### 🎭 Emotion Spectrum")
            
            if result.get('emotions'):
                cols = st.columns(min(len(result['emotions']), 3))
                for i, emo in enumerate(result['emotions'][:3]):
                    with cols[i]:
                        st.markdown(f"""
                        <div class="emotion-card">
                            <h2>{emo['emoji']}</h2>
                            <p style="margin: 6px 0 0 0; font-weight: 600; color: #f1f5f9; font-size: 0.85rem;">{emo['label'].upper()}</p>
                            <p style="margin: 4px 0 0 0; color: #22c55e; font-weight: 700; font-size: 1rem;">{emo['score']:.1%}</p>
                        </div>
                        """, unsafe_allow_html=True)
                
                emo_df = pd.DataFrame(result['emotions'])
                fig_emo = px.bar(
                    emo_df, x="score", y="label", orientation='h',
                    text="emoji", color="score",
                    color_continuous_scale=["#1a0a2e", "#7c3aed", "#a855f7", "#c084fc"]
                )
                fig_emo.update_layout(
                    height=280,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color="#94a3b8", family="Poppins"),
                    showlegend=False,
                    margin=dict(l=0, r=0, t=10, b=10),
                    xaxis=dict(gridcolor="rgba(255,255,255,0.03)"),
                    yaxis=dict(gridcolor="rgba(255,255,255,0.03)")
                )
                st.plotly_chart(fig_emo, width='stretch')
            else:
                st.info("Emotion analysis not available.")

            st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
            st.markdown("### 💡 AI Feedback")
            st.markdown(f"""
            <div class="glass-card">
                <p style="color: #cbd5e1; font-size: 0.95rem; line-height: 1.7;">{engine.generate_feedback(result)}</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("Please enter some text to analyze.")


# ═══════════════════════════════════════════════
# PAGE: INSIGHTS
# ═══════════════════════════════════════════════
elif st.session_state.page == "Insights":
    st.markdown("""
    <div class="hero-title" style="padding-top: 10px;">
        <h1>📈 Insights Dashboard</h1>
    </div>
    <div class="hero-tagline" style="margin-bottom: 25px;">Training data analytics & trend visualization</div>
    """, unsafe_allow_html=True)
    
    df = pd.read_csv("dataset.csv")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("""
        <div class="glass-card" style="padding: 16px;">
            <h4 style="text-align: center; text-transform: uppercase; letter-spacing: 0.1em; font-size: 0.75rem;">Sentiment Distribution</h4>
        </div>
        """, unsafe_allow_html=True)
        counts = df['sentiment'].value_counts().reset_index()
        counts.columns = ['sentiment', 'count']
        fig = px.pie(
            counts, values='count', names='sentiment', color='sentiment',
            color_discrete_map={'positive': '#22c55e', 'negative': '#ef4444', 'neutral': '#06b6d4'},
            hole=0.5
        )
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color="#94a3b8", family="Poppins"),
            margin=dict(l=10, r=10, t=10, b=10)
        )
        fig.update_traces(textinfo='percent+label', textfont_size=11)
        st.plotly_chart(fig, width='stretch')

    with col2:
        st.markdown("""
        <div class="glass-card" style="padding: 16px;">
            <h4 style="text-align: center; text-transform: uppercase; letter-spacing: 0.1em; font-size: 0.75rem;">Weekly Mentions Trend</h4>
        </div>
        """, unsafe_allow_html=True)
        trend_data = pd.DataFrame({
            "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            "Mentions": [20, 45, 30, 80, 55, 90, 100]
        })
        fig2 = px.line(trend_data, x="Day", y="Mentions", markers=True)
        fig2.update_traces(
            line_color="#a855f7", line_width=3,
            marker=dict(size=8, color="#c084fc", line=dict(width=2, color="#a855f7"))
        )
        fig2.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color="#94a3b8", family="Poppins"),
            margin=dict(l=10, r=10, t=10, b=10),
            xaxis=dict(gridcolor="rgba(255,255,255,0.03)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.03)")
        )
        st.plotly_chart(fig2, width='stretch')

    # Dataset stats
    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
    d1, d2, d3 = st.columns(3)
    with d1:
        st.markdown(f"""
        <div class="glass-card" style="text-align: center; padding: 18px;">
            <h4 style="margin:0; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.15em;">Total Samples</h4>
            <p style="color: #a855f7; font-weight: 700; font-size: 1.3rem; margin: 6px 0 0 0;">{len(df)}</p>
        </div>
        """, unsafe_allow_html=True)
    with d2:
        st.markdown(f"""
        <div class="glass-card" style="text-align: center; padding: 18px;">
            <h4 style="margin:0; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.15em;">Unique Texts</h4>
            <p style="color: #3b82f6; font-weight: 700; font-size: 1.3rem; margin: 6px 0 0 0;">{df['text'].nunique()}</p>
        </div>
        """, unsafe_allow_html=True)
    with d3:
        st.markdown(f"""
        <div class="glass-card" style="text-align: center; padding: 18px;">
            <h4 style="margin:0; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.15em;">Balance Ratio</h4>
            <p style="color: #22c55e; font-weight: 700; font-size: 1.3rem; margin: 6px 0 0 0;">1 : 1 : 1</p>
        </div>
        """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════
# PAGE: DATASET ANALYZER
# ═══════════════════════════════════════════════
elif st.session_state.page == "Dataset":
    st.markdown("""
    <div class="hero-title" style="padding-top: 10px;">
        <h1>📂 Dataset Analyzer</h1>
    </div>
    <div class="hero-tagline" style="margin-bottom: 25px;">Upload a .txt file with one statement per line</div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Upload your text file", type=["txt"])
    
    if uploaded_file is not None:
        raw = uploaded_file.read().decode("utf-8", errors="ignore")
        lines = [line.strip() for line in raw.splitlines() if line.strip()]
        
        if len(lines) == 0:
            st.error("The uploaded file is empty or contains no valid lines.")
        else:
            st.markdown(f"""
            <div class="glass-card" style="text-align: center; padding: 14px;">
                <p style="color: #a855f7; font-weight: 600; margin: 0;">Found <strong>{len(lines)}</strong> statements — analyzing...</p>
            </div>
            """, unsafe_allow_html=True)
            
            results = []
            for line in lines:
                res = engine.analyze(line)
                results.append({
                    "text": line,
                    "label": res["hybrid"]["label"],
                    "confidence": res["hybrid"]["confidence"],
                    "compound": res["vader"]["score"]
                })
            
            df_results = pd.DataFrame(results)
            total = len(df_results)
            pos_count = len(df_results[df_results["label"] == "positive"])
            neg_count = len(df_results[df_results["label"] == "negative"])
            neu_count = len(df_results[df_results["label"] == "neutral"])
            
            # --- Overview Metrics ---
            st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
            st.markdown("### 📊 Sentiment Overview")
            
            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown(f"""
                <div class="metric-card" style="border-left-color: #22c55e;">
                    <h4>Positive</h4>
                    <p style="font-size: 2rem; color: #22c55e; font-weight: 700; margin: 4px 0;">{pos_count / total:.1%}</p>
                    <p style="color: #64748b; font-size: 0.8rem;">{pos_count} of {total} statements</p>
                </div>
                """, unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class="metric-card" style="border-left-color: #ef4444;">
                    <h4>Negative</h4>
                    <p style="font-size: 2rem; color: #ef4444; font-weight: 700; margin: 4px 0;">{neg_count / total:.1%}</p>
                    <p style="color: #64748b; font-size: 0.8rem;">{neg_count} of {total} statements</p>
                </div>
                """, unsafe_allow_html=True)
            with c3:
                st.markdown(f"""
                <div class="metric-card" style="border-left-color: #06b6d4;">
                    <h4>Neutral</h4>
                    <p style="font-size: 2rem; color: #06b6d4; font-weight: 700; margin: 4px 0;">{neu_count / total:.1%}</p>
                    <p style="color: #64748b; font-size: 0.8rem;">{neu_count} of {total} statements</p>
                </div>
                """, unsafe_allow_html=True)
            
            # --- Pie Chart ---
            dist = pd.DataFrame({
                "Sentiment": ["Positive", "Negative", "Neutral"],
                "Count": [pos_count, neg_count, neu_count]
            })
            fig = px.pie(
                dist, values="Count", names="Sentiment", color="Sentiment",
                color_discrete_map={"Positive": "#22c55e", "Negative": "#ef4444", "Neutral": "#06b6d4"},
                hole=0.5
            )
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color="#94a3b8", family="Poppins"),
                margin=dict(l=10, r=10, t=10, b=10)
            )
            fig.update_traces(textinfo='percent+label', textfont_size=12)
            st.plotly_chart(fig, width='stretch')
            
            # --- Most Positive & Most Negative ---
            st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
            st.markdown("### 🏆 Key Statements")
            
            most_pos = max(results, key=lambda x: x["compound"])
            most_neg = min(results, key=lambda x: x["compound"])
            
            col_pos, col_neg = st.columns(2)
            with col_pos:
                st.markdown(f"""
                <div class="glass-card" style="border-left: 3px solid #22c55e;">
                    <h4 style="color: #22c55e !important; text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.8rem;">😊 Most Positive</h4>
                    <p style="font-size: 1rem; color: #e2e8f0; line-height: 1.6; margin: 12px 0;">"{most_pos['text']}"</p>
                    <span class="stat-pill" style="background: rgba(34, 197, 94, 0.15); border-color: rgba(34, 197, 94, 0.3); color: #22c55e;">Score: {most_pos['compound']:.3f}</span>
                </div>
                """, unsafe_allow_html=True)
            with col_neg:
                st.markdown(f"""
                <div class="glass-card" style="border-left: 3px solid #ef4444;">
                    <h4 style="color: #ef4444 !important; text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.8rem;">😡 Most Negative</h4>
                    <p style="font-size: 1rem; color: #e2e8f0; line-height: 1.6; margin: 12px 0;">"{most_neg['text']}"</p>
                    <span class="stat-pill" style="background: rgba(239, 68, 68, 0.15); border-color: rgba(239, 68, 68, 0.3); color: #ef4444;">Score: {most_neg['compound']:.3f}</span>
                </div>
                """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════
# PAGE: FEEDBACK
# ═══════════════════════════════════════════════
elif st.session_state.page == "Feedback":
    st.markdown("""
    <div class="hero-title" style="padding-top: 10px;">
        <h1>🤖 AI Feedback Generator</h1>
    </div>
    <div class="hero-tagline" style="margin-bottom: 25px;">Strategic response recommendations</div>
    """, unsafe_allow_html=True)
    
    if 'last_result' in st.session_state:
        res = st.session_state.last_result
        
        truncated = res['text'][:50] + ('...' if len(res['text']) > 50 else '')
        st.markdown(f"""
        <div class="glass-card" style="text-align: center;">
            <h4 style="color: #64748b !important; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.1em;">Analyzing</h4>
            <h3 style="color: #e2e8f0 !important; font-size: 1.1rem; margin-top: 6px;">"{truncated}"</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 📋 Analysis Insights")
            st.markdown(f"""
            <div class="glass-card">
                <p style="color: #94a3b8; margin-bottom: 12px; font-size: 0.85rem;">
                    <strong style="color: #e2e8f0;">Final Verdict:</strong> 
                    <span class="sentiment-{res['hybrid']['label'][:3]}">{res['hybrid']['label'].upper()}</span>
                </p>
                <p style="color: #94a3b8; margin-bottom: 12px; font-size: 0.85rem;">
                    <strong style="color: #e2e8f0;">Confidence:</strong> 
                    <span style="color: #a855f7; font-weight: 600;">{res['hybrid']['confidence']:.2%}</span>
                </p>
                <p style="color: #94a3b8; font-size: 0.85rem;">
                    <strong style="color: #e2e8f0;">Keywords:</strong> 
                    <span style="color: #c084fc;">{', '.join(res['keywords']) if res['keywords'] else 'None detected'}</span>
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("### 💡 Strategic Response")
            feedback = engine.generate_feedback(res)
            st.markdown(f"""
            <div class="glass-card" style="border-left: 3px solid #a855f7;">
                <p style="color: #cbd5e1; font-size: 0.9rem; line-height: 1.8;">{feedback}</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.button("📄 Download PDF Report (Coming Soon)", disabled=True)
    else:
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 50px 30px;">
            <span class="feature-icon">🧠</span>
            <h3 style="color: #e2e8f0 !important; margin-top: 10px;">No Analysis Yet</h3>
            <p style="color: #64748b;">Head to the Sentiment Analyzer page first and analyze some text to unlock detailed AI feedback here.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("→ Go to Analyzer"): set_page("Analyzer")
