# Premium Neon AI Dashboard Theme for Streamlit
# Dark Purple + Black | Glassmorphism | Micro-interactions

CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&display=swap');

    :root {
        --primary: #a855f7;
        --primary-dark: #7c3aed;
        --primary-light: #c084fc;
        --accent-blue: #3b82f6;
        --accent-cyan: #06b6d4;
        --accent-pink: #ec4899;
        --neon-green: #22c55e;
        --neon-red: #ef4444;
        --neon-yellow: #eab308;
        --bg-dark: #0a0a1a;
        --bg-card: rgba(15, 15, 35, 0.6);
        --bg-glass: rgba(255, 255, 255, 0.03);
        --border-glass: rgba(255, 255, 255, 0.08);
        --text-primary: #f1f5f9;
        --text-secondary: #94a3b8;
        --text-muted: #64748b;
        --shadow-glow: 0 0 30px rgba(168, 85, 247, 0.15);
        --shadow-glow-strong: 0 0 60px rgba(168, 85, 247, 0.25);
    }

    /* === GLOBAL === */
    .stApp {
        background: linear-gradient(145deg, #0a0a1a 0%, #1a0a2e 30%, #0f0a20 60%, #0a0a1a 100%) !important;
        color: var(--text-primary) !important;
        font-family: 'Poppins', sans-serif !important;
    }

    /* Background decorative orbs */
    .stApp::before {
        content: '';
        position: fixed;
        top: -20%;
        right: -10%;
        width: 600px;
        height: 600px;
        background: radial-gradient(circle, rgba(168, 85, 247, 0.08) 0%, transparent 70%);
        border-radius: 50%;
        pointer-events: none;
        z-index: 0;
    }
    .stApp::after {
        content: '';
        position: fixed;
        bottom: -20%;
        left: -10%;
        width: 500px;
        height: 500px;
        background: radial-gradient(circle, rgba(59, 130, 246, 0.06) 0%, transparent 70%);
        border-radius: 50%;
        pointer-events: none;
        z-index: 0;
    }

    /* === TYPOGRAPHY === */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Poppins', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em;
    }

    h1 {
        color: transparent !important;
        background: linear-gradient(135deg, #a855f7, #ec4899, #a855f7) !important;
        background-size: 200% auto;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        animation: gradientShift 4s ease infinite;
        text-shadow: none !important;
        font-size: 2.2rem !important;
    }

    h2 {
        color: var(--primary-light) !important;
        text-shadow: 0 0 20px rgba(168, 85, 247, 0.2);
    }

    h3 {
        color: var(--text-primary) !important;
        font-weight: 600 !important;
    }

    h4 {
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
    }

    p, span, label, li {
        font-family: 'Poppins', sans-serif !important;
        color: var(--text-secondary);
    }

    /* === ANIMATIONS === */
    @keyframes gradientShift {
        0% { background-position: 0% center; }
        50% { background-position: 100% center; }
        100% { background-position: 0% center; }
    }

    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes floatSubtle {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-4px); }
    }

    @keyframes pulseGlow {
        0%, 100% { box-shadow: 0 0 20px rgba(168, 85, 247, 0.15); }
        50% { box-shadow: 0 0 35px rgba(168, 85, 247, 0.3); }
    }

    @keyframes shimmer {
        0% { background-position: -200% center; }
        100% { background-position: 200% center; }
    }

    /* === SIDEBAR === */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d0b1e 0%, #150d25 50%, #0d0b1e 100%) !important;
        border-right: 1px solid var(--border-glass) !important;
    }

    section[data-testid="stSidebar"] .stButton > button {
        background: var(--bg-glass) !important;
        border: 1px solid var(--border-glass) !important;
        color: var(--text-primary) !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
        padding: 0.7rem 1.2rem !important;
        border-radius: 14px !important;
        width: 100% !important;
        text-align: left !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: none !important;
        margin-bottom: 6px !important;
        backdrop-filter: blur(10px);
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        background: linear-gradient(135deg, rgba(168, 85, 247, 0.15), rgba(59, 130, 246, 0.1)) !important;
        border-color: rgba(168, 85, 247, 0.3) !important;
        box-shadow: 0 4px 20px rgba(168, 85, 247, 0.15) !important;
        transform: translateX(4px) !important;
    }

    section[data-testid="stSidebar"] .stButton > button:active {
        transform: translateX(2px) scale(0.98) !important;
    }

    /* === MAIN CONTENT BUTTONS === */
    .stApp > section > div > div > div .stButton > button {
        background: linear-gradient(135deg, var(--primary-dark), var(--accent-blue)) !important;
        color: white !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        border-radius: 50px !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.02em;
        transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 20px rgba(124, 58, 237, 0.3) !important;
        position: relative;
        overflow: hidden;
    }

    .stApp > section > div > div > div .stButton > button:hover {
        transform: translateY(-2px) scale(1.03) !important;
        box-shadow: 0 8px 30px rgba(124, 58, 237, 0.45) !important;
    }

    .stApp > section > div > div > div .stButton > button:active {
        transform: translateY(0) scale(0.98) !important;
    }

    /* === GLASS CARD === */
    .glass-card {
        background: var(--bg-glass) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border-radius: 20px !important;
        padding: 28px !important;
        border: 1px solid var(--border-glass) !important;
        margin-bottom: 20px !important;
        box-shadow: var(--shadow-glow) !important;
        transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1) !important;
        animation: fadeInUp 0.5s ease-out;
    }

    .glass-card:hover {
        border-color: rgba(168, 85, 247, 0.2) !important;
        box-shadow: var(--shadow-glow-strong) !important;
        transform: translateY(-3px) !important;
    }

    .glass-card h3 {
        color: var(--text-primary) !important;
        font-size: 1.15rem !important;
        margin-bottom: 8px !important;
    }

    .glass-card p {
        color: var(--text-secondary) !important;
        font-size: 0.9rem !important;
        line-height: 1.6;
    }

    /* === METRIC CARD === */
    .metric-card {
        background: var(--bg-glass) !important;
        backdrop-filter: blur(20px) !important;
        padding: 24px !important;
        border-radius: 18px !important;
        border-left: 4px solid var(--primary) !important;
        border-top: 1px solid var(--border-glass) !important;
        border-right: 1px solid var(--border-glass) !important;
        border-bottom: 1px solid var(--border-glass) !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3) !important;
        margin-bottom: 16px !important;
        transition: all 0.3s ease !important;
        animation: fadeInUp 0.5s ease-out;
    }

    .metric-card:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.4), var(--shadow-glow) !important;
    }

    .metric-card h4 {
        color: var(--text-secondary) !important;
        font-size: 0.8rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
        margin-bottom: 8px !important;
    }

    /* === SENTIMENT COLORS === */
    .sentiment-pos { color: var(--neon-green) !important; font-weight: 700; font-size: 1.3rem; }
    .sentiment-neg { color: var(--neon-red) !important; font-weight: 700; font-size: 1.3rem; }
    .sentiment-neu { color: var(--accent-cyan) !important; font-weight: 700; font-size: 1.3rem; }

    /* === HERO TITLE === */
    .hero-title {
        text-align: center;
        padding: 40px 0 10px 0;
        animation: fadeInUp 0.6s ease-out;
    }

    .hero-title h1 {
        font-size: 3rem !important;
        font-weight: 900 !important;
        margin-bottom: 0 !important;
        line-height: 1.1;
    }

    .hero-tagline {
        text-align: center;
        color: var(--text-muted);
        font-size: 1.05rem;
        font-weight: 300;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin-top: 8px;
        margin-bottom: 40px;
        animation: fadeInUp 0.7s ease-out;
    }

    /* === GRADIENT DIVIDER === */
    .gradient-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--primary), var(--accent-blue), transparent);
        border: none;
        margin: 30px 0;
        border-radius: 2px;
        opacity: 0.5;
    }

    /* === FEATURE CARD (Main Page) === */
    .feature-card {
        background: var(--bg-glass);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-radius: 22px;
        padding: 32px 28px;
        border: 1px solid var(--border-glass);
        text-align: center;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        animation: fadeInUp 0.6s ease-out;
        position: relative;
        overflow: hidden;
    }

    .feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--primary), var(--accent-blue));
        opacity: 0;
        transition: opacity 0.3s ease;
    }

    .feature-card:hover {
        transform: translateY(-6px);
        border-color: rgba(168, 85, 247, 0.25);
        box-shadow: 0 20px 60px rgba(168, 85, 247, 0.15), 0 0 30px rgba(168, 85, 247, 0.08);
    }

    .feature-card:hover::before {
        opacity: 1;
    }

    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 16px;
        display: block;
        animation: floatSubtle 3s ease-in-out infinite;
    }

    .feature-card h3 {
        color: var(--text-primary) !important;
        font-size: 1.1rem !important;
        margin-bottom: 10px !important;
    }

    .feature-card p {
        color: var(--text-muted) !important;
        font-size: 0.85rem !important;
        line-height: 1.5;
    }

    /* === STAT PILL === */
    .stat-pill {
        display: inline-block;
        background: linear-gradient(135deg, rgba(168, 85, 247, 0.15), rgba(59, 130, 246, 0.1));
        border: 1px solid rgba(168, 85, 247, 0.2);
        border-radius: 50px;
        padding: 6px 18px;
        font-size: 0.75rem;
        color: var(--primary-light);
        font-weight: 500;
        letter-spacing: 0.05em;
    }

    /* === TEXT AREA === */
    .stTextArea textarea {
        background: var(--bg-glass) !important;
        border: 1px solid var(--border-glass) !important;
        border-radius: 16px !important;
        color: var(--text-primary) !important;
        font-family: 'Poppins', sans-serif !important;
        font-size: 0.95rem !important;
        padding: 16px !important;
        transition: all 0.3s ease !important;
    }

    .stTextArea textarea:focus {
        border-color: rgba(168, 85, 247, 0.4) !important;
        box-shadow: 0 0 20px rgba(168, 85, 247, 0.1) !important;
    }

    /* === FILE UPLOADER === */
    .stFileUploader {
        background: var(--bg-glass) !important;
        border: 2px dashed var(--border-glass) !important;
        border-radius: 18px !important;
        padding: 20px !important;
        transition: all 0.3s ease !important;
    }

    .stFileUploader:hover {
        border-color: rgba(168, 85, 247, 0.3) !important;
    }

    /* === ALERTS / INFO BOXES === */
    .stAlert {
        background: var(--bg-glass) !important;
        border-radius: 14px !important;
        border: 1px solid var(--border-glass) !important;
    }

    /* === LOGO STYLE (Sidebar) === */
    .sidebar-logo {
        text-align: center;
        padding: 20px 0 10px 0;
    }

    .sidebar-logo h1 {
        font-size: 1.6rem !important;
        font-weight: 800 !important;
        background: linear-gradient(135deg, #a855f7, #ec4899) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
        letter-spacing: 0.08em;
    }

    .sidebar-logo p {
        color: var(--text-muted);
        font-size: 0.65rem;
        text-transform: uppercase;
        letter-spacing: 0.2em;
        margin-top: -6px;
    }

    .sidebar-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(168, 85, 247, 0.3), transparent);
        border: none;
        margin: 12px 0 16px 0;
    }

    /* === POWERED BY FOOTER === */
    .powered-by {
        text-align: center;
        margin-top: 50px;
        padding: 20px;
        animation: fadeInUp 0.8s ease-out;
    }

    .powered-by p {
        color: var(--text-muted) !important;
        font-size: 0.75rem !important;
        letter-spacing: 0.12em !important;
        text-transform: uppercase !important;
    }

    /* === EMOTION CARD === */
    .emotion-card {
        background: var(--bg-glass);
        backdrop-filter: blur(16px);
        border-radius: 18px;
        padding: 18px 14px;
        border: 1px solid var(--border-glass);
        text-align: center;
        transition: all 0.3s ease;
        animation: fadeInUp 0.5s ease-out;
    }

    .emotion-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        border-color: rgba(168, 85, 247, 0.2);
    }

    .emotion-card h2 {
        -webkit-text-fill-color: unset !important;
        background: none !important;
        color: inherit !important;
        font-size: 2rem !important;
        margin: 0 !important;
    }

    /* === SCROLLBAR === */
    ::-webkit-scrollbar {
        width: 6px;
    }
    ::-webkit-scrollbar-track {
        background: var(--bg-dark);
    }
    ::-webkit-scrollbar-thumb {
        background: var(--primary-dark);
        border-radius: 3px;
    }

    /* === PLOTLY CHARTS — dark background === */
    .js-plotly-plot .plotly .modebar {
        background: transparent !important;
    }

    /* === GLOBAL TEXT FIX — Force all text visible on dark bg === */
    .stApp label,
    .stApp .stFileUploader label,
    .stApp .stTextArea label,
    .stApp .stTextInput label,
    .stApp .stSelectbox label,
    .stApp .stMultiSelect label,
    .stApp .stNumberInput label,
    .stApp .stSlider label {
        color: var(--text-primary) !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 500 !important;
    }

    /* File uploader inner text */
    .stFileUploader div,
    .stFileUploader span,
    .stFileUploader p,
    .stFileUploader small,
    .stFileUploader section {
        color: var(--text-secondary) !important;
    }

    /* Force the hidden file input to remain transparent so its text doesn't bleed through */
    .stFileUploader input[type="file"] {
        color: transparent !important;
        background: transparent !important;
    }

    .stFileUploader input[type="file"]::file-selector-button {
        display: none !important;
    }

    .stFileUploader button,
    .stFileUploader button span {
        color: var(--primary-light) !important;
    }

    .stFileUploader button {
        border-color: var(--primary) !important;
        background: rgba(168, 85, 247, 0.1) !important;
        border-radius: 8px !important;
        padding: 0.4rem 1rem !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
        box-shadow: none !important;
        transform: none !important;
        position: relative !important;
        overflow: visible !important;
    }

    .stFileUploader button:hover {
        background: rgba(168, 85, 247, 0.2) !important;
        transform: none !important;
        box-shadow: none !important;
    }

    .stFileUploader button::before,
    .stFileUploader button::after {
        display: none !important;
    }

    /* All widget text, markdown, and general content */
    .stMarkdown p,
    .stMarkdown li,
    .stMarkdown span,
    .stText,
    div[data-testid="stText"] {
        color: var(--text-secondary) !important;
    }

    /* Strong / bold text */
    .stMarkdown strong,
    .stMarkdown b {
        color: var(--text-primary) !important;
    }

    /* Subheader text */
    .stApp [data-testid="stSubheader"] {
        color: var(--primary-light) !important;
    }

    /* Warning/info/error/success box text */
    .stAlert p,
    .stAlert span,
    .stAlert div {
        color: var(--text-primary) !important;
    }

    /* Drag and drop zone text */
    [data-testid="stFileUploaderDropzoneInstructions"] div,
    [data-testid="stFileUploaderDropzoneInstructions"] span,
    [data-testid="stFileUploaderDropzoneInstructions"] small,
    [data-testid="stFileUploaderDropzoneInstructions"] button span {
        color: var(--text-secondary) !important;
    }

    /* Upload limit text (200MB per file etc) */
    .stFileUploader small {
        color: var(--text-muted) !important;
    }

</style>
"""
