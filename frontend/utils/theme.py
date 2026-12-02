import streamlit as st


def inject_serene_light_theme() -> None:
    """
    Apply an editorial wellness palette with ivory canvas, jade accents, and porcelain cards.
    """
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

        #MainMenu, footer, header, [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] {
            display: none !important;
        }

        :root {
            --bg-cloud: #F7F9FC;
            --surface-white: #FFFFFF;
            --iris-deep: #4338CA;
            --iris-primary: #4F46E5;
            --iris-soft: #EEF2FF;
            --teal-deep: #0F766E;
            --teal-primary: #0D9488;
            --teal-soft: #CCFBF1;
            --ink-primary: #0F172A;
            --ink-secondary: #475569;
            --border-hairline: #E2E8F0;
        }

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            -webkit-font-smoothing: antialiased;
        }
        html, body { color: var(--ink-primary) !important; }

        h1, h2, h3, .editorial-serif {
            font-family: 'Fraunces', Georgia, serif !important;
            color: #0F172A !important;
            letter-spacing: -0.025em;
        }

        @keyframes mistDrift {
            0%   { background-position: 0% 50%; }
            50%  { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        .stApp {
            background:
                radial-gradient(circle at 10% 10%, rgba(199, 210, 254, 0.55) 0%, transparent 44%),
                radial-gradient(circle at 90% 14%, rgba(167, 243, 208, 0.48) 0%, transparent 44%),
                radial-gradient(circle at 50% 88%, rgba(224, 242, 254, 0.55) 0%, transparent 50%),
                linear-gradient(135deg, #F8FAFC 0%, #F3F6FB 50%, #F6FAF9 100%) !important;
            background-size: 135% 135% !important;
            animation: mistDrift 24s ease infinite !important;
            background-attachment: fixed !important;
        }

        .block-container {
            padding-top: 1.2rem !important;
            padding-bottom: 4rem !important;
            max-width: 1180px !important;
        }

        @keyframes revealUp {
            from { opacity: 0; transform: translateY(16px); }
            to   { opacity: 1; transform: translateY(0); }
        }

        /* Top Glass Navbar */
        .editorial-topbar {
            background: rgba(255, 255, 255, 0.88);
            backdrop-filter: blur(22px);
            -webkit-backdrop-filter: blur(22px);
            border: 1px solid #E2E8F0;
            border-radius: 999px;
            padding: 10px 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            margin-bottom: 14px;
            box-shadow: 0 10px 28px -12px rgba(79, 70, 229, 0.14);
            animation: revealUp 0.45s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .brand-lockup { display: flex; align-items: center; gap: 12px; }
        .brand-emblem {
            width: 40px; height: 40px; border-radius: 50%;
            background: linear-gradient(135deg, #4F46E5 0%, #0D9488 100%);
            display: flex; align-items: center; justify-content: center;
            color: #FFFFFF !important; font-size: 1.2rem;
            box-shadow: 0 6px 16px rgba(79, 70, 229, 0.28);
        }
        .brand-wordmark {
            font-family: 'Fraunces', serif !important;
            font-size: 1.55rem; font-weight: 700; color: #0F172A !important; line-height: 1;
        }
        .brand-sub {
            font-size: 0.72rem; font-weight: 700; letter-spacing: 0.8px;
            text-transform: uppercase; color: #4F46E5 !important;
        }
        .sos-chip {
            background: linear-gradient(135deg, #EF4444, #DC2626);
            color: #FFFFFF !important;
            font-size: 0.8rem; font-weight: 800;
            padding: 7px 16px; border-radius: 999px;
            box-shadow: 0 4px 14px rgba(220, 38, 38, 0.26);
        }
        .sos-chip * { color: #FFFFFF !important; }

        /* Hero Banner: Deep Indigo-to-Teal Serenity */
        .sanctuary-hero {
            background: linear-gradient(135deg, #312E81 0%, #4338CA 45%, #0D9488 100%);
            border-radius: 30px;
            padding: 42px 44px;
            color: #FFFFFF !important;
            position: relative;
            overflow: hidden;
            box-shadow: 0 24px 52px -16px rgba(67, 56, 202, 0.34);
            animation: revealUp 0.6s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .sanctuary-hero h1 {
            font-family: 'Fraunces', serif !important;
            color: #FFFFFF !important;
            font-size: 3rem; font-weight: 600; line-height: 1.12;
            margin: 0 0 14px 0;
        }
        .sanctuary-hero p {
            color: #E0E7FF !important;
            font-size: 1.06rem; line-height: 1.65; margin: 0; max-width: 560px;
        }
        .hero-eyebrow {
            display: inline-block;
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.28);
            color: #EEF2FF !important;
            padding: 5px 14px; border-radius: 999px;
            font-size: 0.76rem; font-weight: 700; letter-spacing: 0.8px;
            margin-bottom: 16px;
        }

        /* Crisp White Cards */
        .spa-card {
            background: rgba(255, 255, 255, 0.94);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
            border: 1px solid #E2E8F0;
            border-radius: 24px;
            padding: 26px 28px;
            box-shadow: 0 10px 30px -12px rgba(15, 23, 42, 0.06);
            margin-bottom: 20px;
            transition: transform 0.32s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.32s ease, border-color 0.32s ease;
            animation: revealUp 0.5s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .spa-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 22px 42px -14px rgba(79, 70, 229, 0.15);
            border-color: #A5B4FC;
        }

        /* Cohesive Pill Navigation Buttons */
        .stButton>button, .stDownloadButton>button {
            border-radius: 999px !important;
            font-weight: 700 !important;
            font-size: 0.88rem !important;
            padding: 8px 16px !important;
            transition: transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.22s ease !important;
        }
        button[kind="primary"] {
            background: linear-gradient(135deg, #4F46E5 0%, #0D9488 100%) !important;
            color: #FFFFFF !important;
            border: none !important;
            box-shadow: 0 8px 20px -4px rgba(79, 70, 229, 0.34) !important;
        }
        button[kind="primary"] * { color: #FFFFFF !important; }
        button[kind="primary"]:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 12px 26px -4px rgba(79, 70, 229, 0.44) !important;
        }
        button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.90) !important;
            color: #1E293B !important;
            border: 1px solid #CBD5E1 !important;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04) !important;
        }
        button[kind="secondary"] * { color: #1E293B !important; }
        button[kind="secondary"]:hover {
            background: #EEF2FF !important;
            border-color: #818CF8 !important;
            color: #3730A3 !important;
            transform: translateY(-2px) !important;
        }

        /* Chat Bubbles */
        .stChatMessage {
            background: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 22px !important;
            padding: 18px 24px !important;
            margin-bottom: 14px !important;
            box-shadow: 0 6px 20px -8px rgba(79, 70, 229, 0.08) !important;
            animation: revealUp 0.35s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .stChatMessage p, .stChatMessage div, .stChatMessage li {
            color: #0F172A !important;
            font-size: 1rem !important;
            line-height: 1.68 !important;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(255, 255, 255, 0.85);
            padding: 6px;
            border-radius: 999px;
            border: 1px solid #E2E8F0;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 999px !important;
            padding: 8px 20px !important;
            font-weight: 700 !important;
            color: #334155 !important;
        }
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #4F46E5, #0D9488) !important;
            color: #FFFFFF !important;
        }
        .stTabs [aria-selected="true"] * { color: #FFFFFF !important; }

        /* Notice & Crisis Cards */
        .notice-warm {
            background: linear-gradient(135deg, #FFFBEB 0%, #FEF3C7 100%);
            border: 1px solid #FDE68A;
            border-left: 5px solid #D97706;
            border-radius: 18px;
            padding: 16px 22px;
            color: #78350F !important;
            margin: 18px 0;
            line-height: 1.6;
        }
        .notice-warm * { color: #78350F !important; }

        .crisis-card-spa {
            background: linear-gradient(135deg, #FFF5F5 0%, #FEE2E2 100%);
            border: 1.5px solid #FCA5A5;
            border-radius: 22px;
            padding: 22px 24px;
            margin-bottom: 18px;
            box-shadow: 0 10px 26px -10px rgba(220, 38, 38, 0.16);
            transition: transform 0.25s ease;
        }
        .crisis-card-spa:hover { transform: translateY(-3px); }
        .crisis-num-pill {
            background: linear-gradient(135deg, #DC2626, #B91C1C);
            color: #FFFFFF !important;
            font-weight: 800; padding: 5px 15px; border-radius: 999px; font-size: 0.96rem;
        }

        [data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 18px;
            padding: 14px 18px;
        }

        /* Warm, editorial wellness palette */
        :root {
            --bg-cloud: #F7F8F3;
            --surface-white: #FFFFFF;
            --iris-deep: #173F37;
            --iris-primary: #286B5D;
            --iris-soft: #EAF3EE;
            --teal-deep: #1D5A4D;
            --teal-primary: #4B907C;
            --teal-soft: #DCEDE5;
            --ink-primary: #1D302B;
            --ink-secondary: #687871;
            --border-hairline: #E4EAE4;
        }

        ::selection { background: #DCEDE5; color: #173F37; }
        :focus-visible { outline: 3px solid #77A994 !important; outline-offset: 3px; }

        .stApp {
            background:
                radial-gradient(ellipse at 4% 2%, rgba(220, 237, 229, 0.72), transparent 34%),
                radial-gradient(ellipse at 94% 8%, rgba(246, 232, 214, 0.62), transparent 32%),
                linear-gradient(145deg, #F8F9F5 0%, #F2F5EF 54%, #F8F7F1 100%) !important;
            background-attachment: fixed !important;
            background-size: auto !important;
            animation: none !important;
        }
        .block-container {
            max-width: 1260px !important;
            padding: 1.35rem 2rem 4rem !important;
        }
        html, body { color: #1D302B !important; }
        h1, h2, h3, .editorial-serif { color: #1D302B !important; }
        .sanctuary-hero h1,
        .sanctuary-hero h1 [data-heading-text] { color: #FFFFFF !important; }
        .sanctuary-art {
            position: relative;
            min-height: 360px;
            height: 100%;
            overflow: hidden;
            isolation: isolate;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 28px;
            background:
                radial-gradient(circle at 16% 24%, rgba(255, 255, 255, 0.7) 0 1px, transparent 2px),
                radial-gradient(circle at 78% 20%, rgba(255, 255, 255, 0.65) 0 1px, transparent 2px),
                radial-gradient(circle at 88% 40%, rgba(255, 255, 255, 0.5) 0 1px, transparent 2px),
                radial-gradient(ellipse at 50% 37%, rgba(122, 173, 139, 0.42), transparent 42%),
                linear-gradient(155deg, #173F37 0%, #286B5D 100%);
            box-shadow: 0 24px 54px -28px rgba(23, 63, 55, 0.55);
        }
        .art-orbit {
            position: absolute;
            left: 50%;
            top: 17%;
            width: 184px;
            aspect-ratio: 1;
            border: 1px dashed rgba(250, 244, 227, 0.35);
            border-radius: 50%;
            transform: translateX(-50%);
        }
        .art-sun {
            position: absolute;
            left: 50%;
            top: calc(17% + 45px);
            width: 94px;
            aspect-ratio: 1;
            border-radius: 50%;
            background: radial-gradient(circle at 38% 34%, #FFF9E9, #F0D8A8 82%);
            box-shadow: 0 0 0 12px rgba(244, 231, 207, 0.08), 0 0 48px rgba(244, 231, 207, 0.23);
            transform: translateX(-50%);
        }
        .art-hill {
            position: absolute;
            z-index: 1;
            width: 130%;
            left: -15%;
            border-radius: 50% 50% 0 0 / 24% 28% 0 0;
        }
        .art-hill-back {
            bottom: -27%;
            height: 65%;
            background: linear-gradient(160deg, #4B907C, #245D50);
            transform: rotate(-5deg);
        }
        .art-hill-front {
            bottom: -40%;
            left: -3%;
            width: 120%;
            height: 68%;
            background: linear-gradient(145deg, #75A88A, #347565);
            transform: rotate(5deg);
        }
        .art-caption {
            position: absolute;
            z-index: 2;
            left: 26px;
            bottom: 22px;
            color: rgba(255, 255, 255, 0.82) !important;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }

        .editorial-topbar {
            background: rgba(255, 255, 255, 0.9);
            border: 1px solid rgba(220, 229, 221, 0.9);
            border-radius: 22px;
            padding: 12px 20px;
            box-shadow: 0 12px 34px -22px rgba(27, 62, 51, 0.36);
            margin-bottom: 12px;
        }
        .brand-emblem {
            background: linear-gradient(145deg, #2F7866, #173F37);
            box-shadow: 0 6px 16px rgba(40, 107, 93, 0.2);
            border-radius: 14px;
        }
        .brand-wordmark { color: #1D302B !important; }
        .brand-sub { color: #54796B !important; letter-spacing: 0.65px; }
        .nav-caption {
            color: #48665A !important;
            font-size: 0.68rem;
            font-weight: 800;
            letter-spacing: 0.12em;
            margin: 14px 0 7px 4px;
        }
        .nav-caption span {
            color: #87958C !important;
            font-size: 0.74rem;
            font-weight: 500;
            letter-spacing: 0;
            margin-left: 9px;
        }
        .st-key-mobile_nav_container { display: none; }
        .sos-chip {
            background: #FFF1EA;
            color: #9B4F38 !important;
            border: 1px solid #F3D5C7;
            box-shadow: none;
        }
        .sos-chip * { color: #9B4F38 !important; }

        .sanctuary-hero {
            background:
                radial-gradient(ellipse at 85% 8%, rgba(115, 166, 135, 0.3), transparent 42%),
                linear-gradient(135deg, #173F37 0%, #225C4F 58%, #347565 100%);
            border-radius: 28px;
            box-shadow: 0 24px 54px -28px rgba(23, 63, 55, 0.55);
        }
        .sanctuary-hero h1 { font-size: clamp(2.35rem, 4vw, 3.35rem); }
        .hero-eyebrow {
            background: rgba(255, 255, 255, 0.11);
            border-color: rgba(255, 255, 255, 0.22);
            letter-spacing: 0.65px;
        }
        .spa-card {
            background: rgba(255, 255, 255, 0.88);
            border-color: #E4EAE4;
            border-radius: 22px;
            box-shadow: 0 12px 34px -24px rgba(27, 62, 51, 0.36);
            backdrop-filter: blur(12px);
        }
        .spa-card:hover {
            border-color: #B7D1C2;
            box-shadow: 0 18px 38px -24px rgba(40, 107, 93, 0.34);
            transform: translateY(-2px);
        }
        .stButton > button, .stDownloadButton > button {
            min-height: 2.7rem;
            border-radius: 14px !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em;
        }
        button[kind="primary"] {
            background: linear-gradient(135deg, #286B5D, #347C68) !important;
            box-shadow: 0 8px 18px -8px rgba(40, 107, 93, 0.55) !important;
        }
        button[kind="primary"]:hover {
            background: linear-gradient(135deg, #215B4F, #286B5D) !important;
            box-shadow: 0 12px 22px -8px rgba(40, 107, 93, 0.52) !important;
        }
        button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.78) !important;
            color: #315247 !important;
            border: 1px solid #DCE6DE !important;
            box-shadow: 0 2px 8px rgba(26, 58, 48, 0.035) !important;
        }
        button[kind="secondary"] * { color: #315247 !important; }
        button[kind="secondary"]:hover {
            background: #EAF3EE !important;
            border-color: #A9C9B6 !important;
            color: #173F37 !important;
        }
        .stChatMessage {
            border-color: #E2EAE3 !important;
            border-radius: 20px !important;
            box-shadow: 0 10px 24px -20px rgba(27, 62, 51, 0.4) !important;
        }
        .stTabs [data-baseweb="tab-list"] {
            background: rgba(255, 255, 255, 0.74);
            border-color: #E1E9E1;
            border-radius: 16px;
        }
        .stTabs [data-baseweb="tab"] { border-radius: 11px !important; }
        .stTabs [aria-selected="true"] {
            background: #286B5D !important;
        }
        .notice-warm {
            background: linear-gradient(110deg, #FFF8EE, #FFF4E8);
            border-color: #F0DDC0;
            border-left-color: #CE9363;
        }
        [data-testid="stMetric"] {
            background: rgba(255, 255, 255, 0.85);
            border-color: #E4EAE4;
            border-radius: 16px;
        }
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stSelectbox"] [data-baseweb="select"] > div {
            border-color: #DCE6DE;
            border-radius: 12px;
        }
        [data-testid="stTextInput"] input:focus,
        [data-testid="stTextArea"] textarea:focus {
            border-color: #6C9D86;
            box-shadow: 0 0 0 1px #6C9D86;
        }

        @media (max-width: 760px) {
            .block-container { padding: 0.8rem 1rem 3rem !important; }
            .editorial-topbar { border-radius: 18px; padding: 12px 14px; }
            .sanctuary-hero { padding: 30px 24px; }
            .sanctuary-hero h1 { font-size: 2.35rem; }
            .spa-card { padding: 20px; }
            .stButton > button { white-space: normal !important; line-height: 1.25 !important; }
            .st-key-desktop_navigation { display: none !important; }
            .st-key-mobile_nav_container {
                display: block !important;
                margin: 0 0 14px;
            }
            .st-key-mobile_nav_container [data-testid="stSelectbox"] [data-baseweb="select"] > div {
                min-height: 2.8rem;
                border-radius: 14px;
                background: rgba(255, 255, 255, 0.92);
                border-color: #DCE6DE;
            }
        }
        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                scroll-behavior: auto !important;
                transition-duration: 0.01ms !important;
            }
        }
    </style>
    """, unsafe_allow_html=True)
