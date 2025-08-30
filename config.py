import os

# --- API KEYS ---
NEWS_API_KEY = "YOUR_NEWS_API_KEY_HERE" # Placeholder for GitHub
API_NINJAS_KEY = "YOUR_API_NINJAS_KEY_HERE" # Placeholder for GitHub


# --- DATA SOURCES ---
TICKERS = [
    # --- US Market ---

    # Mega-Cap Tech & Growth
    "AAPL", "MSFT", "GOOGL", "GOOG", "AMZN", "NVDA", "META", "TSLA", "NFLX",
    "ADBE", "CRM", "ORCL", "SAP", "INTC", "AMD", "QCOM", "AVGO", "TXN", "MU",

    # Financials & Payments
    "JPM", "BAC", "WFC", "GS", "MS", "C", "V", "MA", "PYPL", "AXP",
    "BLK", "BRK-B", "SPGI", "SCHW", "COF", "USB", "PNC",

    # Healthcare
    "JNJ", "UNH", "PFE", "MRK", "LLY", "ABBV", "TMO", "MDT", "DHR",
    "GILD", "AMGN", "BMY", "ABT", "CVS", "CI", "ANTM", "ISRG", "SYK",

    # Consumer Discretionary & Staples
    "WMT", "COST", "HD", "NKE", "MCD", "SBUX", "TGT", "LOW", "DIS",
    "KO", "PEP", "PG", "PM", "MO", "CL", "KMB", "MDLZ",

    # Industrials & Energy
    "CAT", "BA", "DE", "HON", "GE", "UNP", "UPS", "FDX", "LMT", "RTX",
    "XOM", "CVX", "SLB", "COP", "EOG",

    # Communications & Other
    "VZ", "T", "CMCSA", "IBM", "ACN", "NEE", "DUK", "SO",

    # More S&P 500 Components
    "AOS", "AES", "AFL", "A", "APD", "AKAM", "ALB", "ARE", "ALGN",
    "ALLE", "LNT", "ALL", "AMCR", "AEE", "AEP", "AIG", "AMT", "AWK", "AMP",
    "AME", "APH", "ADI", "ANSS", "AON", "APA", "AMAT", "APTV",
    "ADM", "ANET", "AJG", "AIZ", "ATO", "ADSK", "ADP", "AZO", "AVB", "AVY",
    "BKR", "BALL", "BDX", "WRB", "BR", "BSX", "BBY", "BIO", "TECH",
    "BIIB", "BK", "BAX", "BBWI", "BWA", "BXP", "BMY",
    "CHRW", "CDMMMNS", "CZR", "CPT", "CPB", "COF", "CAH", "KMX",
    "CCL", "CARR", "CTLT", "CBOE", "CBRE", "CDW", "CE", "CNC",
    "CNP", "CDAY", "CF", "CRL", "CHTR", "CMG", "CB",
    "CHD", "CI", "CINF", "CTAS", "CSCO", "C", "CFG", "CLX", "CME",
    "CMS", "CTSH", "CL", "CMCSA", "CMA", "CAG", "COP", "ED",
    "STZ", "COO", "CPRT", "GLW", "CTVA", "CTRA", "CCI", "CSX",
    "CMI", "CVS", "DHI", "DHR", "DRI", "DVA", "DE", "DAL", "XRAY",
    "DVN", "DXCM", "FANG", "DLR", "DFS", "DIS", "DG", "DLTR", "D",
    "DPZ", "DOV", "DOW", "DTE", "DUK", "DD", "DXC", "EMN", "ETN",
    "EBAY", "ECL", "EIX", "EW", "EA", "EL", "LLY", "EMR", "ENPH",
    "ETR", "EOG", "EPAM", "EFX", "EQIX", "EQR", "ESS", "ELV", "ETSY",
    "RE", "EVRG", "ES", "EXC", "EXPE", "EXPD", "EXR", "XOM", "FFIV",
    "FDS", "FAST", "FRT", "FDX", "FITB", "FSLR", "FE", "FIS", "FISV",
    "FLT", "FMC", "F", "FTNT", "FTV", "FOXA", "FOX", "BEN", "FCX",
    "GRMN", "IT", "GE", "GNRC", "GD", "GIS", "GM", "GPC", "GILD",
    "GL", "GPN", "GS", "HAL", "HIG", "HAS", "HCA", "PEAK", "HSIC",
    "HSY", "HES", "HPE", "HLT", "HOLX", "HD", "HON", "HRL", "HST",
    "HWM", "HPQ", "HUM", "HBAN", "HII", "IBM", "IEX", "IDXX", "ITW",
    "ILMN", "INCY",
    
    # --- Indian Market (NSE) - Deduplicated List ---
    "360ONE.NS", "3MINDIA.NS", "5PAISA.NS", "AARTISURF.NS", "AARTIIND.NS",
    "AAVAS.NS", "ABAN.NS", "ABBOTINDIA.NS", "ABB.NS", "ABCAPITAL.NS",
    "ABFRL.NS", "ABMD.NS", "ABT.NS", "ACC.NS", "ACGL.NS", "ACI.NS",
    "ACCO.NS", "ADANIENT.NS", "ADANIGREEN.NS", "ADANIENSOL.NS", "ADANIPORTS.NS",
    "ADANIPOWER.NS", "ADANITRANS.NS", "ADVENZYMES.NS", "AEE.NS", "AEGISLOG.NS",
    "AFFLE.NS", "AFG.NS", "AIRTELPP.NS", "AJANTPHARM.NS", "AKZOINDIA.NS",
    "ALEMBIC.NS", "ALKEM.NS", "ALKYLAMINE.NS", "ALLCARGO.NS", "ALOKINDS.NS",
    "ALXN.NS", "AMARAJABAT.NS", "AMBER.NS", "AMBUJACEM.NS", "AMRUTANJAN.NS",
    "ANANDRATHI.NS", "ANANTRAJ.NS", "ANGELONE.NS", "ANURAS.NS", "APARINDS.NS",
    "APEX.NS", "APL.NS", "APLAPOLLO.NS", "APOLLOHOSP.NS", "APOLLOTYRE.NS",
    "APTUS.NS", "ARW.NS", "ASAHIINDIA.NS", "ASHOKLEY.NS", "ASIANHOTELS.NS",
    "ASIANPAINT.NS", "ASTRAZEN.NS", "ASTRAL.NS", "ATGL.NS", "ATUL.NS",
    "AUBANK.NS", "AUROPHARMA.NS", "AVANTIFEED.NS", "AWL.NS", "AXISBANK.NS",
    "BAJAJ-AUTO.NS", "BAJAJFINANCE.NS", "BAJAJFINSV.NS", "BAJAJHLDNG.NS",
    "BALAMINES.NS", "BALKRISIND.NS", "BALRAMCHIN.NS", "BANDHANBNK.NS",
    "BANKBARODA.NS", "BANKINDIA.NS", "BBTC.NS", "BEML.NS", "BEL.NS",
    "BHARATFORG.NS", "BHARTIARTL.NS", "BHEL.NS", "BIOCON.NS", "BLS.NS",
    "BMS.NS", "BOSCHLTD.NS", "BPCL.NS", "BRITANNIA.NS", "BSE.NS",
    "CADILAHC.NS", "CANBK.NS", "CASTROLIND.NS", "CEREBRA.NS", "CGPOWER.NS",
    "CHENNPETRO.NS", "CHOLAFIN.NS", "CIPLA.NS", "CLEAN.NS", "COALINDIA.NS",
    "COLPAL.NS", "CONCOR.NS", "CUMMINSIND.NS", "DABUR.NS", "DALBHARAT.NS",
    "DEEPAKNTR.NS", "DELHIVERY.NS", "DELTACORP.NS", "DMART.NS", "DRREDDY.NS",
    "EICHERMOT.NS", "EMAMILTD.NS", "ESCORTS.NS", "EVEREADY.NS", "EXIDEIND.NS",
    "FEDERALBNK.NS", "GAIL.NS", "GMRINFRA.NS", "GODREJAGRO.NS", "GODREJCP.NS",
    "GODREJIND.NS", "GODREJPROP.NS", "GOLDBEES.NS", "GRANULES.NS",
    "GRAPHITE.NS", "GRASIM.NS", "GUJGAS.NS", "HAVELLS.NS", "HCLTECH.NS",
    "HDFCBANK.NS", "HDFCLIFE.NS", "HEROMOTOCO.NS", "HINDALCO.NS",
    "HINDUNILVR.NS", "IBULHSGFIN.NS", "ICICIBANK.NS", "ICICIPRULI.NS",
    "IDBI.NS", "IDFCFIRSTB.NS", "INDIACEM.NS", "INDIAMART.NS", "INDIGO.NS",
    "INDUSINDBK.NS", "INFY.NS", "IOB.NS", "IPCALAB.NS", "IRCTC.NS", "ITC.NS",
    "J&KBANK.NS", "JINDALSTEL.NS", "JUBLFOOD.NS", "JSWSTEEL.NS",
    "KOTAKBANK.NS", "LICI.NS", "LT.NS", "LUPIN.NS", "M&M.NS",
    "MAHABANK.NS", "MANAPPURAM.NS", "MARICO.NS", "MARUTI.NS",
    "MCDOWELL-N.NS", "MFSL.NS", "MGL.NS", "MINDTREE.NS", "MPHASIS.NS",
    "MRF.NS", "NATIONALUM.NS", "NAUKRI.NS", "NESTLEIND.NS", "NIFTYBEES.NS",
    "NTPC.NS", "NUEVO.NS", "OBEROIRLTY.NS", "ONGC.NS", "PEL.NS",
    "PERSISTENT.NS", "PETRONET.NS", "PFIZER.NS", "PIDILITIND.NS", "PNB.NS",
    "POLYCAB.NS", "POWERGRID.NS", "PRAJIND.NS", "PVR.NS", "PVRINOX.NS",
    "RAMCOCEM.NS", "RATNAMANI.NS", "RECL.NS", "RELIANCE.NS", "SAIL.NS",
    "SBIN.NS", "SBILIFE.NS", "SHREECEM.NS", "SIEMENS.NS", "SUNPHARMA.NS",
    "SUNTV.NS", "SUZLON.NS", "SYNGENE.NS", "TATACHEM.NS", "TATACONSUM.NS",
    "TATAPOWER.NS", "TATASTEEL.NS", "TCS.NS", "TECHM.NS", "TIINDIA.NS",
    "TIRUMALCHEM.NS", "TITAN.NS", "TVSMOTOR.NS", "ULTRACEMCO.NS",
    "UPL.NS", "VEDL.NS", "VBL.NS", "VOLTAS.NS", "WABAG.NS", "WIPRO.NS",
    "YESBANK.NS", "ZEEL.NS", "ZETA.NS", "ZOMATO.NS", "ZYDUSLIFE.NS",
]


MACRO_INDICATOR_FRED = "DGS10"


# --- DATA INGESTION & FEATURE ENGINEERING ---
HISTORY_PERIOD = "2y"
HISTORY_INTERVAL = "1d"
ROLL_WINDOW_VOL = 10
SMA_SHORT = 10
SMA_LONG = 50
RSI_PERIOD = 14
MACD_SHORT = 12
MACD_LONG = 26

# --- UNSTRUCTURED DATA ANALYSIS ---
EVENT_KEYWORDS = {
    "Negative_Debt": ["debt restructuring", "covenant breach", "default risk"],
    "Negative_Demand": ["declining demand", "weak sales", "reduced guidance", "headwinds"],
    "Negative_Legal": ["lawsuit", "investigation", "regulatory action", "fine"],
    "Positive_Growth": ["record revenue", "strong growth", "expansion", "new partnership", "beating expectations"],
    "Positive_Innovation": ["breakthrough", "new product", "successful launch", "innovation"]
}


# --- MODEL TRAINING ---
PREDICTION_HORIZON_DAYS = 30
FEATURE_COLS = [
    "Return", "Volatility", "TrendRatio", "RSI", "MACD", "Liquidity",
    "PE", "PB", "MarketCap", "Beta", "ProfitMargin",
    "MacroIndicator",
    "NewsSentiment", "TranscriptSentiment",
    "Negative_Debt", "Negative_Demand", "Negative_Legal",
    "Positive_Growth", "Positive_Innovation"
]

# --- DATABASE ---
# Construct an absolute path to the database file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "credit_intelligence.db")
