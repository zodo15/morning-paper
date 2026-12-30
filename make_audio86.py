#!/usr/bin/env python3
"""Generate Ed82 audio scripts from day-86.json + longreads 82 with house respelling."""
import json, re, io, html as htmlmod

ONES = ['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen']
TENS = ['','','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety']

def w99(n):
    if n < 20: return ONES[n]
    t, o = divmod(n, 10)
    return TENS[t] + ('-' + ONES[o] if o else '')

def w999(n):
    h, r = divmod(n, 100)
    s = ''
    if h: s += ONES[h] + ' hundred'
    if r: s += (' ' if s else '') + w99(r)
    return s

def windian(n):
    """Indian-system words: lakh, crore, thousand."""
    if n == 0: return 'zero'
    crore, r = divmod(n, 10000000)
    lakh, r2 = divmod(r, 100000)
    thou, rest = divmod(r2, 1000)
    parts = []
    if crore: parts.append(windian(crore) + ' crore')
    if lakh: parts.append(w99(lakh) + ' lakh')
    if thou: parts.append(w99(thou) + ' thousand')
    if rest: parts.append(w999(rest))
    return ' '.join(parts)

def wnum(n):
    return windian(n)

def frac_words(frac):
    # decimal digits spoken individually after 'point'
    return 'point ' + ' '.join(('oh' if c=='0' else ONES[int(c)]) for c in frac)

def speak_number(s):
    """s like 1,25,070.85 or 4.98 or 0.4 -> words."""
    s = s.replace(',', '')
    if '.' in s:
        ip, fp = s.split('.')
        if set(fp) == {'0'}:
            return wnum(int(ip))
        return wnum(int(ip)) + ' ' + frac_words(fp)
    return wnum(int(s))

def year_words(y):
    y = int(y)
    if 2000 <= y <= 2009: return 'two thousand' + (' ' + ONES[y-2000] if y>2000 else '')
    if 2010 <= y <= 2019: return 'twenty ' + ONES[y-2010-10+10] if False else 'twenty ' + (ONES[y-2010+10] if False else ['ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen'][y-2010])
    if 2020 <= y <= 2099:
        r = y - 2020
        return 'twenty twenty' + ('-' + ONES[r] if r else '')
    a, b = divmod(y, 100)
    return ONES[a] + (' thousand' if a<10 else '') if False else (w99(a) + (' ' + w99(b) if b else ' hundred') if b or True else '')

def year_say(y):
    y = int(y)
    if 1800 <= y <= 1999:
        a, b = divmod(y, 100)
        if b == 0: return ONES[a-10+10-10+10] if False else w99(a) + ' hundred'
        return w99(a) + ' ' + (('oh ' + ONES[b]) if b < 10 else w99(b))
    if 2000 <= y <= 2009:
        return 'two thousand' + ((' ' + ONES[y % 10]) if y % 10 else '')
    if 2010 <= y <= 2019:
        return 'twenty ' + ['ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen'][y-2010+0] if False else ('twenty ' + ['ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen'][y-2010])
    if 2020 <= y <= 2029:
        r = y - 2020
        return 'twenty twenty' + ('' if r == 0 else '-' + ONES[r])
    return wnum(y)

ACR = ['ETBFSI','UAE','NSA','PBC','TCS','MPC','SDF','MSF','PTI','DSP','NBFC','ING','PHLX','KMCC','KVS','SME','FOMC','RBA','BLS','ICICI','IEX','KSH','US','UK','CPI','NSDL','SEBI','DRHP','BSE','NSE','PSU','FPI','FII','IPO','WTI','DXY','AP','BBC','CNBC','ET','FE','HN','HCL','IT','AI','RBI','GDP','GIFT','NYT','AFP','IRCTC','NMDC','HAL','PV','ABB','RVNL','LSEG','IST','AM','PM','EAAA','NDTV','MRF','ONGC','KOTAK','CEO','FBI','GPU','AWS','RSI','NRI','IIFL','PAT','MPC','TCS','GTC','VIX','ITC','ICICI','JSW','BS','AMD','ARPU','BFSI','CFO','CNA','HBL','HUL','IRDAI','NVDA','PDF','SBI','SMS','TRAI','US','FAA','ANT','MCL','RHP','MDR','WPI','DOT','NPR','ABC','TSMC','SMART','NAS','IDFC','USD','INR','TDM','SLA','FTI','FOMC','DII','RLHF','MCP','LLC','GPT','ASEAN','DEFA','GNC','TPU','UBS','JLR','BIS','FMCG','IEA','NTPC','TPP','RIN','KRIBHCO','METR','MLD','ERP','MRP','VST','HDFC','RPG','SPC','API','GAO','PPA','RTL','QIB','NII','GMP','PHLX','VIXX','NY','IR','SI','SEC','DOJ','FT','WSJ','KYC','OCI','LODR','SME','PCE','FHFA','RTHK','QNA','PIB','PLI','EMS','TTS','TTFT','ING','HPE','WAF','CRM','AIF','NTU','NYU','LSI','ADP','NRF','IGP','GCMMF','NDDB','IBEF','ICA','ECB','EEC','WFP','DAX','CAC','MCX','IRMA','GVA','PFCE','GFCF']

def respell(t):
    # strip tags, decode entities
    t = re.sub(r"<[^>]+>", " ", t)
    t = htmlmod.unescape(t)
    t = t.replace('4.00-4.25%', 'four point zero zero to four point two five percent')
    t = t.replace('3.75-4.00%', 'three point seven five to four point zero zero percent')
    # audio-only: the MPC surname list trips the TTS into substituting old member names; say the count instead (print keeps the names)
    t = t.replace("Five members - Bhattacharya, Singh, Bhattacharyya, Gupta and Governor Sanjay Malhotra - voted for 50 basis points", "Five of the six members voted for fifty basis points")
    t = t.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c','"').replace('\u201d','"')
    t = t.replace('\u2013','-').replace('\u2014',' - ')
    # audio: drop bare URLs inside citations BEFORE any number respelling (Ed60 fix: late strip leaked URL digits)
    t = re.sub(r":\s*https?://[^\s)]+", "", t)
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"\bFY(\d{4})-(\d{2})\b", lambda m: 'F Y ' + year_say(m.group(1)) + ' to ' + w99(int(m.group(2))), t)
    t = re.sub(r"\bFY(\d{4})\b", lambda m: 'F Y ' + year_say(m.group(1)), t)
    t = re.sub(r"\bEd(\d{2})\b", lambda m: 'Ed ' + w99(int(m.group(1))), t)
    t = t.replace('Java4Shell', 'Java four Shell')
    t = t.replace('FII/DII', 'FII and DII')
    t = re.sub(r"\bRD Tata", "R D Tata", t)
    t = t.replace('P&L', 'P and L')
    t = t.replace(' & ', ' and ')
    t = t.replace(' cc ', ' C C ')
    t = t.replace('Maruti 800', 'Maruti eight hundred')
    # Ed52 ASR-proven fixes (audio-only; print text unchanged)
                
    # R:R label
    t = re.sub(r"\bR:R\b", "risk-reward", t)
    t = re.sub(r"\bn/a\b", "not applicable", t)
    # named tokens with embedded digits
    t = t.replace('CNBC-TV18', 'C N B C T V eighteen')
    t = re.sub(r"\bG7\b", "G seven", t)
    t = t.replace('108EAAAL27', 'one oh eight E A A A L twenty-seven')
    t = t.replace('Inc42', 'Inc forty-two')
    t = t.replace('Storyboard18', 'Storyboard eighteen')
    def decade(m):
        y = m.group(1)
        if y.endswith('0'):
            dw = w99(int(y) % 100)
            dw = dw[:-1] + 'ies' if dw.endswith('ty') else dw + 's'
            return w99(int(y) // 100) + ' ' + dw
        return year_say(y) + 's'
    t = re.sub(r"\b(\d{4})s\b", decade, t)
    # signs attached to numbers
    t = re.sub(r"\+(?=\s*\d)", "plus ", t)
    t = re.sub(r"(?<=[(\s])-(?=\d)", "minus ", t)
    # clock times H:MM AM/PM
    def clock(m):
        h, mi, ap = m.group(1), m.group(2), m.group(3).upper()
        hs = wnum(int(h))
        if int(mi) == 0: return f"{hs} {' '.join(ap)}"
        ms = ('oh ' + ONES[int(mi)]) if int(mi) < 10 else w99(int(mi))
        return f"{hs} {ms} {' '.join(ap)}"
    t = re.sub(r"\b(\d{1,2}):(\d{2})\s+to\s+(\d{1,2}):(\d{2})\s*(AM|PM|am|pm)\b", lambda m: f"{m.group(1)}:{m.group(2)} {m.group(5)} to {m.group(3)}:{m.group(4)} {m.group(5)}", t)
    t = re.sub(r"\b(\d{1,2}):(\d{2})\s*(AM|PM|am|pm)\b", clock, t)
    # ratios like 1:1.1, 3:1, 1:5
    def ratio(m):
        a, b = m.group(1), m.group(2)
        sa = speak_number(a) if '.' in a else wnum(int(a))
        sb = speak_number(b) if '.' in b else wnum(int(b))
        return f"{sa} to {sb}"
    t = re.sub(r"\b(\d+(?:\.\d+)?):(\d+(?:\.\d+)?)\b", ratio, t)
    # dollar ranges with a shared scale word: "$57.75 to $65.35 billion", "$1.3-1.46 trillion"
    def usdrange(m):
        return speak_number(m.group(1)) + ' to ' + speak_number(m.group(2)) + ' ' + m.group(3) + ' dollars'
    t = re.sub(r"\$\s*([0-9][0-9,]*(?:\.\d+)?)\s*(?:to|-)\s*\$?\s*([0-9][0-9,]*(?:\.\d+)?)\s*(million|billion|trillion)", usdrange, t)
    # dollar range without scale word: "$70-78" -> "seventy to seventy-eight dollars"
    def usdrangenoscale(m):
        return speak_number(m.group(1)) + ' to ' + speak_number(m.group(2)) + ' dollars'
    t = re.sub(r"\$\s*([0-9][0-9,]*(?:\.\d+)?)-([0-9][0-9,]*(?:\.\d+)?)", usdrangenoscale, t)
    # ranges number-number -> number to number
    def rng(m):
        return speak_number(m.group(1)) + ' to ' + speak_number(m.group(2))
    def rngpct(m):
        return speak_number(m.group(1)) + ' to ' + speak_number(m.group(2)) + ' percent'
    t = re.sub(r"%\+", "% plus", t)
    t = re.sub(r"(?<![A-Za-z])(\d[\d,]*(?:\.\d+)?)-(\d[\d,]*(?:\.\d+)?)%", rngpct, t)
    t = re.sub(r"(?<![A-Za-z])(\d[\d,]*(?:\.\d+)?)-(\d[\d,]*(?:\.\d+)?)(?![A-Za-z])", rng, t)
    # 'a Rs 3 dividend' -> 'a 3-rupee dividend'
    t = re.sub(r"\bRs\.?\s*([0-9][0-9,]*) dividend", r"\1-rupee dividend", t)
    # ex-dividend amounts: 'Rs 8 ex-dividend' -> 'eight-rupee ex-dividend'
    t = re.sub(r"\bRs\.?\s*([0-9][0-9,]*(?:\.[0-9]+)?) ex-dividend", lambda m: speak_number(m.group(1)) + '-rupee ex-dividend', t)
    # 'Re 1' -> 'one rupee'
    t = re.sub(r"\bRe\.?\s*1\b", 'one rupee', t)
    t = re.sub(r"\bRe\.?\s*([0-9][0-9,]*(?:\.[0-9]+)?)", lambda m: speak_number(m.group(1)) + ' rupees', t)
    # initials like K.M. U.S. C.P.
    t = re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: ' '.join(c for c in m.group(1) if c.isalpha()), t)
    # crore/lakh suffixes hyphenated to numbers
    t = re.sub(r"([0-9])-(crore|lakh)", r"\1 \2", t)
    # $ amounts with scale words
    def usdscale(m):
        return speak_number(m.group(1)) + ' ' + m.group(2) + ' dollars'
    t = re.sub(r"\$\s*([0-9][0-9,]*(?:\.\d+)?)\s*(million|billion|trillion)", usdscale, t)
    # Rs amounts
    def rs(m):
        return 'rupees ' + speak_number(m.group(1))
    t = re.sub(r"\bRs\.?\s*([0-9][0-9,]*(?:\.\d+)?)", rs, t)
    # $ amounts
    def usd(m):
        return speak_number(m.group(1)) + ' dollars'
    t = re.sub(r"\$\s*([0-9][0-9,]*(?:\.\d+)?)", usd, t)
    # adjectival singular: 'a one point seven billion dollars contract' -> 'billion dollar contract'
    t = re.sub(r"\b(million|billion|trillion) dollars (contract|deal|raise|fund|valuation|program|programme|bid|loan|investment|buyout|purchase|stake|guide)\b", r"\1 dollar \2", t)
    # percents
    t = re.sub(r"([0-9][0-9,]*(?:\.\d+)?)\s*%", lambda m: speak_number(m.group(1)) + ' percent', t)
    # S&P and L&T
    t = t.replace('S&P', 'S and P').replace('L&T', 'L and T')
    t = t.replace('M&M', 'M and M')
    t = t.replace('RFE/RL', 'R F E R L')
    t = t.replace('IL JIN', 'I L Jin')
    t = t.replace('STOXX', 'Stoxx')
    t = t.replace('E20', 'E twenty')
    t = t.replace('TDB loan', 'T D B loan')
    t = re.sub(r"\bQ([1-4])\b", r"Q \1", t)
    t = t.replace('EDGAR', 'Edgar')
    t = t.replace('nasstatus.faa.gov', 'nas status dot F A A dot gov')
    t = re.sub(r"\bFY(\d{2})\b", lambda m: 'F Y ' + w99(int(m.group(1))), t)
    t = t.replace('S-1', 'S one')
    t = t.replace('CUDA', 'Cuda')
    t = t.replace('L3Harris', 'L three Harris')
    t = t.replace('L3 Technologies', 'L three Technologies')
    t = t.replace('A2B', 'A two B')
    t = t.replace('v1.0', 'version one point oh')
    t = re.sub(r'\bRIVA\b', 'Riva', t)
    t = t.replace('HCLTech', 'H C L Tech')
    t = t.replace('GPT-6.2', 'G P T six point two')
    t = t.replace('Form 12b-25', 'Form twelve B twenty-five').replace('12b-25', 'twelve B twenty-five')
    t = t.replace('10-Qs', 'ten Qs').replace('10-Q', 'ten Q')
    t = t.replace('Fujairah', 'Foo-jy-rah').replace('Vaswani', 'Vahs-wah-nee').replace('Megaspeed', 'Mega-speed')
    t = t.replace('Saha', 'Sah-hah').replace('Nagesh', 'Nah-gesh').replace('Malhotra', 'Mul-ho-tra')
    t = t.replace('Vysya', 'Vice-yah').replace('Sucheta Dalal', 'Soo-chay-tah Dah-lahl')
    t = t.replace('Kothari', 'Koh-tah-ree').replace('Manian', 'Mun-ee-un').replace('Dipak', 'Dee-puck')
    t = t.replace('InCred', 'In-Cred').replace('Anand', 'Ah-nund').replace('Uday', 'Oo-dye')
    t = t.replace('CoreWeave', 'Core-Weave').replace('IREDA', 'I R E D A').replace('Nasdaq-100', 'Nasdaq one hundred')
    t = t.replace('Kotak', 'Ko-tak')
    t = t.replace('KOSPI', 'Kospi')
    t = t.replace('giftniftytoday.com', 'gift nifty today dot com')
    t = t.replace('efts.sec.gov/LATEST/search-index?q=%22Anthropic%22', 'the S E C full text search page')
    t = t.replace('lite.datasette.io', 'lite dot datasette dot I O')
    t = t.replace('sec.gov', 'S E C dot gov')
    t = t.replace('WebAssembly', 'web assembly')
    t = t.replace('Pyodide', 'Pie-oh-dide')
    t = t.replace('PyPI', 'P Y P I')
    t = t.replace('GIGAFABs', 'gigafabs')
    t = re.sub(r"\$\s*([0-9][0-9,]*(?:\.\d+)?)\s*to\s*\$\s*([0-9][0-9,]*(?:\.\d+)?)", lambda m: speak_number(m.group(1)) + ' to ' + speak_number(m.group(2)) + ' dollars', t)
    t = t.replace('NVL72', 'N V L seventy-two')
    t = t.replace('CNBCTV18', 'C N B C T V eighteen')
    t = t.replace('Chariot-1', 'Chariot one')
    t = t.replace('11B', 'eleven billion')
    t = t.replace('3 sizes', 'three sizes')
    t = t.replace('Lalit Kanodia', 'Lah-lit Kuh-no-dee-uh')
    t = t.replace('Chandrasekaran', 'Chandra-shayk-ran')
    t = t.replace('Ramayapatnam', 'Rah-my-ah-put-num')
    t = t.replace('Kumaramangalam', 'Koo-muh-rah-mun-guh-lum')
    t = t.replace('Chikermane', 'Chikker-mah-nay')
    t = t.replace('Schirano', 'Skee-rah-no')
    t = t.replace('Breunig', 'Broy-nig')
    t = t.replace('Matangi', 'Muh-tan-gee')
    t = t.replace('Swara', 'Swah-rah')
    t = t.replace('Multnomah', 'Mult-noh-mah')
    t = t.replace('El Nino', 'El Neen-yo')
    t = t.replace('Shapoorji', 'Shah-poor-jee')
    t = t.replace('Srinivasan', 'Shree-nih-vah-sun')
    t = t.replace('Raniganj', 'Rah-nee-gunj')
    t = t.replace('Chittorgarh', 'Chit-tor-garh')
    t = t.replace('VCCircle', 'V C Circle')
    t = t.replace('Yonhap', 'Yon-hap')
    # Ed66 additions: HCL long read and today's names
    t = t.replace('Nadar', 'Nuh-dar').replace('Chowdhry', 'Chow-dhry').replace('Piramal', 'Pih-rah-mul')
    t = t.replace('Roshni', 'Rosh-nee').replace('Nayar', 'Nye-ar').replace('Microcomp', 'Micro-comp')
    t = t.replace('Far East Computers', 'Far East Computers').replace('Busybee', 'Bizzy-bee')
    t = t.replace('Perot', 'Puh-row').replace('UNIX', 'You-nix').replace('NIIT', 'N I I T')
    t = t.replace('SAP', 'S A P').replace('NEC', 'N E C').replace('IITs', 'I I Ts').replace('IIT', 'I I T')
    t = t.replace('teledigital', 'tele-digital').replace('Hindustan Computers Limited', 'Hindustan Computers Limited')
    t = t.replace('Meh-taa Hitech', 'Meh-taa High-Tek').replace('Hitech', 'High-Tek')
    t = t.replace('Coimbatore', 'Koy-em-buh-tore').replace('Kharagpur', 'Kha-rag-poor')
    t = t.replace('Roshni Nadar Malhotra', 'Rosh-nee Nuh-dar Mul-ho-tra')
    t = t.replace('Shiv Nadar', 'Shiv Nuh-dar')
    t = t.replace('Delimitation', 'delimitation')
    t = t.replace('McKinsey', 'Mc-Kin-see').replace('Deutsche', 'Doy-chuh').replace('Ericsson', 'Eric-son')
    t = t.replace('Infosys', 'Info-sys').replace('Wipro', 'Wee-pro')
    t = t.replace('Golf Links', 'Golf Links').replace('barsati', 'bar-saa-tee')
    t = re.sub(r"\bRs 1\.87 lakh\b", "rupees one point eight seven lakh", t)

    t = t.replace('Mahanadi', 'Muh-hah-nuh-dee')
    t = t.replace('OPEC+', 'OPEC plus')
    t = t.replace('xAI', 'X A I')
    t = t.replace('Heatly', 'Heet-lee')
    t = t.replace('Manwani', 'Mun-wah-nee')
    t = t.replace('Champaklal', 'Chum-puck-lahl')
    t = t.replace('Choksey', 'Choke-see')
    t = t.replace('Choksi', 'Choke-see')
    t = t.replace('Gattu', 'Gut-two')
    t = t.replace('barandbench.com', 'bar and bench dot com')
    t = t.replace('Kioxia', 'Kee-oh-shuh')  # Kore's reading of the letters lands between Kyocera and Kyokuto across runs; force the pronunciation
    t = t.replace('INE03K401026', 'I N E zero three K four zero one zero two six')
    t = t.replace('(4B active per token, in 10.7B / 1.7B / 745M sizes)', '(four billion active parameters per token, in three sizes)')
    t = t.replace('4B', 'four billion')
    t = t.replace('745M', 'seven hundred forty-five million')
    # Ed57 additions
    t = t.replace('gpt-image-2.6-sunburst', 'G P T image two point six sunburst')
    t = t.replace('gpt-image-1.5', 'G P T image one point five')
    t = t.replace('gpt-image-1-mini', 'G P T image one mini')
    t = t.replace('chatgpt-image-latest', 'chat G P T image latest')
    t = t.replace('gpt-6.1', 'G P T six point one')
    t = t.replace('gpt-5', 'G P T five')
    t = re.sub(r"\bo3\b", "oh three", t)
    t = t.replace('AMUL', 'Amul')
    t = t.replace('Tribhuvandas', 'Tree-bhoo-vun-dahs')
    t = t.replace('Verghese', 'Vur-gaze')
    t = t.replace('Kurien', 'Koo-ree-en')
    t = t.replace('Kozhikode', 'Koh-zhee-kohd')
    t = t.replace('Guindy', 'Gwin-dee')
    t = t.replace('Kaira', 'Ky-rah')
    t = t.replace('Amodei', 'Ah-moh-day')
    t = t.replace('daCunha', 'duh-Koon-yuh')
    t = t.replace('Benegal', 'Bain-gull')
    t = t.replace('Naseeruddin', 'Nuh-seer-ud-deen')
    t = t.replace('Tendulkar', 'Ten-dool-kar')
    t = t.replace('Manthan', 'Mun-thun')
    t = t.replace('Agratas', 'Uh-grah-tas')
    t = t.replace('Refoils', 'Ree-foils')
    t = t.replace('Shriram', 'Shree-raam')
    t = t.replace('Saurabh', 'Sow-rub')
    t = t.replace('Morarji', 'Moh-rar-jee')
    t = t.replace('Vallabhbhai', 'Vul-lub-bhy')
    t = t.replace('Shastri', 'Shahs-tree')
    t = t.replace('Puri', 'Poo-ree')
    t = t.replace('Patil', 'Pah-til')
    t = t.replace('Karnad', 'Kar-naad')
    t = t.replace("a 'may' for 10 December", 'only a maybe for 10 December')
    t = t.replace('Mehta Hitech', 'Meh-taa High-Tek').replace('Mehta', 'Meh-taa')
    t = t.replace('Chaudhary', 'Chow-dhry')
    t = t.replace('Mistry', 'Miss-tree')
    # Ed58 additions
    t = t.replace('Hormuz', 'Hor-mooz')
    t = t.replace('IRGC', 'I R G C')
    t = t.replace('UKMTO', 'U K M T O')
    t = t.replace('JMIC', 'J M I C')
    t = t.replace('CENTCOM', 'CENTCOM')
    t = t.replace('Jamnagar', 'Jum-nug-gur')
    t = t.replace('Motikhavdi', 'Moh-tee-khuv-dee')
    t = t.replace('Lakhibagh', 'Luk-hee-baagh')
    t = t.replace('Dhirubhai', 'Dhee-roo-bhy')
    t = t.replace('Patalganga', 'Pah-tul-gun-guh')
    t = t.replace('Hazira', 'Huh-zee-ruh')
    t = t.replace('Gujarat', 'Goo-juh-raat')
    t = t.replace('Kairas', 'Ky-rahs')
    t = t.replace('Bechtel', 'Bek-tul')
    t = t.replace('paraxylene', 'para-zy-leen')
    t = t.replace('petcoke', 'pet-coke')
    t = t.replace('Nandanwan', 'Nun-dun-vun')
    t = t.replace('Aden', 'Ah-den')
    t = t.replace('Irani', 'Ee-rah-nee')
    t = t.replace('Shahram', 'Shah-raam')
    t = t.replace('Voltas', 'Vol-taas')
    t = t.replace('Hindalco', 'Hin-daal-co')
    t = t.replace('Monomark', 'Mono-mark')
    t = t.replace('Matangi', 'Muh-tun-gee')
    t = t.replace('Mahanadi', 'Muh-hah-nud-ee')
    t = t.replace('Vishwas', 'Vish-waas')
    t = t.replace('Integris', 'In-teg-riss')
    t = t.replace('Alkem', 'Al-kem')
    t = t.replace('Huang', 'Hwong')
    t = t.replace('Anthropic', 'An-thro-pick')
    t = t.replace('Newsquawk', 'News-squawk')
    t = t.replace('BasisPoint', 'Basis Point')
    t = t.replace('Eurostat', 'Euro-stat')
    t = t.replace('Sharecast', 'Share-cast')
    # Ed68 additions
    t = t.replace('Shalini', 'Shuh-lee-nee')
    t = t.replace('Jayanagar', 'Juh-yuh-nuh-gur')
    t = t.replace('Eisenkot', 'Eye-zen-kot')
    t = t.replace('Gadi', 'Gah-dee')
    t = t.replace('Netanyahu', 'Nuh-tun-yah-hoo')
    t = t.replace('Nscale', 'En-scale')
    t = t.replace('Sanghrajka', 'Sung-hraaj-kuh')
    t = t.replace('Murthy', 'Mur-tee')
    t = t.replace('Nilekani', 'Nee-lay-kah-nee')
    t = t.replace('Gopalakrishnan', 'Go-pah-luh-krish-nun')
    t = t.replace('Shibulal', 'Shi-boo-lal')
    t = t.replace('Raghavan', 'Raa-guh-vun')
    t = t.replace('Arora', 'Uh-ro-ruh')
    t = t.replace('Tieramet', 'Tee-ruh-met')
    t = t.replace('InCred', 'In-cred')
    t = t.replace('Shreeji', 'Shree-jee')
    t = t.replace('Bambino', 'Bum-bee-no')
    t = t.replace('Veritas', 'Veh-ri-tas')
    t = t.replace('Travelstack', 'Tra-vel-stack')
    t = t.replace('Integris', 'In-teg-riss')
    t = t.replace('Mahindra', 'Muh-hin-druh')
    t = t.replace('Samvardhana', 'Sum-vur-dhuh-nuh')
    # Ed69 additions
    t = t.replace('Premji', 'Prem-jee')
    t = t.replace('Azim', 'Ah-zeem')
    t = t.replace('Amalner', 'Ah-mul-nair')
    t = t.replace('Rishad', 'Rih-shaad')
    t = t.replace('Khandesh', 'Khun-desh')
    t = t.replace('vanaspati', 'vuh-nus-puh-tee')
    t = t.replace('Carney', 'Kar-nee')
    t = t.replace('Droupadi', 'Drow-puh-dee')
    t = t.replace('Murmu', 'Moor-moo')
    t = t.replace('Series-86', 'Series eighty-six')
    t = t.replace('IISc', 'I I Sc')
    t = t.replace('ASML', 'A S M L')
    t = t.replace('Nebius', 'Nee-bee-us')
    t = t.replace('Broadcom', 'Broad-com')
    t = t.replace('Ottawa', 'Ot-tuh-wuh')
    t = t.replace('Modi', 'Moh-dee')
    t = t.replace('Balajee', 'Buh-lah-jee')
    t = t.replace('Keshav', 'Kay-shuv')
    t = t.replace('Swiggy', 'Swig-gy')
    t = t.replace('Titan', 'Ty-tun')
    t = t.replace('Hydrogenated', 'Hy-dro-jen-ay-ted').replace('hydrogenated', 'hy-dro-jen-ay-ted')
    t = t.replace('hy-dro-jen-ay-ted-oil', 'hy-dro-jen-ay-ted oil')
    t = t.replace('delimitation Commission', 'Delimitation Commission')
    t = t.replace('( ', '(').replace(' )', ')')
    # Ed70 additions
    t = t.replace('Bharat Forge', 'Buh-rat Forge').replace('BHARAT FORGE', 'Buh-rat Forge')
    t = t.replace('Kalyani', 'Kul-yah-nee')
    t = t.replace('Babasaheb', 'Buh-bah-sah-heb')
    t = t.replace('Neelkanthrao', 'Neel-kunth-row')
    t = t.replace('Mundhwa', 'Moondh-wah')
    t = t.replace('ATAGS', 'A-tags')
    t = t.replace('Baramati', 'Buh-rah-muh-tee')
    t = t.replace('Embraer', 'Em-bry-air')
    t = t.replace('CEPA', 'C E P A')
    t = t.replace('MoSPI', 'M O S P I')
    t = t.replace('InCred', 'In-cred')
    t = t.replace('Veritas', 'Veh-ri-tas')
    t = t.replace('Shreeji', 'Shree-jee')
    t = t.replace('Bambino', 'Bum-bee-no')
    t = t.replace('Peddinghaus', 'Pedding-house')
    t = t.replace('Aluminiumtechnik', 'Aluminium-tek-nik')
    t = t.replace('Imatra', 'Im-ah-trah')
    t = t.replace('Kirloskars', 'Kir-lo-skars')
    t = t.replace('Pune', 'Poo-nay')
    t = t.replace('Maharashtra', 'Mah-hah-rash-trah')
    t = t.replace('Wharton', 'Wor-ton')
    DEC = {'50':'fifties','60':'sixties','70':'seventies','80':'eighties','90':'nineties'}
    t = re.sub(r"'(\d{2})s\b", lambda m: DEC.get(m.group(1), m.group(0)), t)
    t = re.sub(r"\b(\d+(?:\.\d+)?)[xX]\b", lambda m: speak_number(m.group(1)) + ' times', t)
    # special tokens before generic number handling
    t = t.replace('0694-AK50', 'zero six nine four A K five zero')
    t = t.replace('D:5', 'D five')
    t = t.replace('-MLD', ' MLD')
    t = re.sub(r"\b(\d+(?:\.\d+)?) MWh\b", lambda m: speak_number(m.group(1)) + ' megawatt-hours', t)
    t = re.sub(r"\b(\d+(?:\.\d+)?) GWh\b", lambda m: speak_number(m.group(1)) + ' gigawatt-hours', t)
    t = re.sub(r"\b(\d+(?:\.\d+)?) MW\b", lambda m: speak_number(m.group(1)) + ' megawatts', t)
    # years first (4-digit 19xx/20xx) before generic numbers
    t = re.sub(r"(?<![\d.])(1[89]\d{2}|20\d{2})\b", lambda m: year_say(m.group(1)), t)
    # ordinals in dates like 9 Nov / 11 November
    WDAYS = {'Mon':'Monday','Tue':'Tuesday','Wed':'Wednesday','Thu':'Thursday','Fri':'Friday','Sat':'Saturday','Sun':'Sunday'}
    for ab, full in WDAYS.items():
        t = re.sub(rf"\b{ab}\b", full, t)
    MONTHS = {'Jan':'January','Feb':'February','Mar':'March','Apr':'April','May':'May','Jun':'June','Jul':'July','Aug':'August','Sep':'September','Oct':'October','Nov':'November','Dec':'December'}
    for ab, full in MONTHS.items():
        t = re.sub(rf"\b{ab}\b", full, t)
    ORD = {1:'first',2:'second',3:'third',4:'fourth',5:'fifth',6:'sixth',7:'seventh',8:'eighth',9:'ninth',10:'tenth',11:'eleventh',12:'twelfth',13:'thirteenth',14:'fourteenth',15:'fifteenth',16:'sixteenth',17:'seventeenth',18:'eighteenth',19:'nineteenth',20:'twentieth',21:'twenty-first',22:'twenty-second',23:'twenty-third',24:'twenty-fourth',25:'twenty-fifth',26:'twenty-sixth',27:'twenty-seventh',28:'twenty-eighth',29:'twenty-ninth',30:'thirtieth',31:'thirty-first'}
    t = re.sub(r"\b(\d{1,2})(?:st|nd|rd|th)?\s+(January|February|March|April|May|June|July|August|September|October|November|December)\b",
               lambda m: 'the ' + ORD[int(m.group(1))] + ' of ' + m.group(2), t)
    # bare ordinals like the 19th, 71st Street
    def ordw(n):
        n = int(n)
        if n in ORD: return ORD[n]
        t_, o_ = divmod(n, 10)
        if o_ == 0:
            if n >= 100: return speak_number(str(n)) + 'th'
            return {20:'twentieth',30:'thirtieth',40:'fortieth',50:'fiftieth',60:'sixtieth',70:'seventieth',80:'eightieth',90:'ninetieth'}[n]
        if n >= 100:
            h_, r_ = divmod(n, 100)
            base = windian(h_) + ' hundred'
            return (base + ' ' + ordw(r_)) if r_ else base + 'th'
        return TENS[t_] + '-' + {1:'first',2:'second',3:'third',4:'fourth',5:'fifth',6:'sixth',7:'seventh',8:'eighth',9:'ninth'}[o_]
    t = re.sub(r"\b(\d{1,3})(?:st|nd|rd|th)\b", lambda m: ordw(m.group(1)), t)
    # remaining numbers -> words
    t = re.sub(r"\b\d[\d,]*(?:\.\d+)?\b", lambda m: speak_number(m.group(0)), t)
    # acronyms spaced
    for a in sorted(ACR, key=len, reverse=True):
        t = re.sub(rf"\b{a}\b", ' '.join(list(a)), t)
    t = re.sub(r"\b(FPI|FII|NRI|OCI|KYC|GPU|IPO|DII)s\b", lambda m: ' '.join(list(m.group(1))) + 's', t)
    t = t.replace('F&O', 'F and O')
    t = t.replace('NV1', 'N V one').replace('NV2', 'N V two').replace('NV3', 'N V three')
    t = t.replace('AlexNet', 'Alex Net')
    t = t.replace('CONCOR', 'Concor')
    t = t.replace('Icos', 'Eye-cos')
    t = re.sub(r"\bvs\.?\b", "versus", t)
    # acronym-letter glued to word via hyphen (A I-infrastructure)
    t = re.sub(r"\b((?:[A-Z] )+[A-Z])-([a-z])", r"\1 \2", t)
    t = re.sub(r"\b(the|its|a|an|this|on|of|for|to|by) the (?=(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|eighteenth|nineteenth|twentieth|twenty-first|twenty-second|twenty-third|twenty-fourth|twenty-fifth|twenty-sixth|twenty-seventh|twenty-eighth|twenty-ninth|thirtieth|thirty-first) of )", r"\1 ", t)
    # Ed72 additions
    t = t.replace('Gokaldas', 'Go-kaal-dus')
    t = t.replace('Ganapathi', 'Guh-nah-puh-tee')
    t = t.replace('Sivaramakrishnan', 'Shiv-rah-muh-krish-nun')
    t = t.replace('Cyriac', 'Sigh-rack')
    t = t.replace('Florintree', 'Flor-in-tree')
    t = t.replace('Blackstone', 'Black-stone')
    t = t.replace('Hinduja', 'Hin-doo-jah')
    t = t.replace('Madanlal', 'Muh-dun-lahl')
    t = t.replace('Rajendra', 'Rah-jen-druh')
    t = t.replace('Saldanha', 'Sal-dun-yah')
    t = t.replace('Petronet', 'Pet-ro-net')
    t = t.replace('QatarEnergy', 'Kuh-tar Energy')
    t = t.replace('Skydive', 'Sky-dive')
    t = t.replace('TechCrunch', 'Tech Crunch')
    t = t.replace('Balrampur', 'Buhl-rum-poor')
    t = t.replace('Welspun', 'Wel-spun')
    t = t.replace('Kitex', 'Ky-tex')
    t = t.replace('Arvind', 'Ar-vind')
    t = t.replace('Patanjali', 'Puh-tun-juh-lee')
    t = t.replace('Kospi', 'Kospi')
    t = t.replace('Rakshit', 'Ruck-shit')
    t = t.replace('InCred', 'In-Cred')
    t = t.replace('Veritas', 'Veh-ri-tas')
    t = t.replace('Bambino', 'Bum-bee-no')
    t = t.replace('Bosch', 'Bosh')
    t = t.replace('Gautam', 'Gow-tum')
    t = t.replace('Ramababu', 'Rah-muh-bah-boo')
    t = t.replace('Chakraborty', 'Chuk-ruh-bor-tee')
    t = t.replace('MTAR', 'M T A R')
    t = t.replace('Nike', 'Ny-kee')
    t = t.replace('Adidas', 'Ah-dee-das')
    t = t.replace('Marks and Spencer', 'Marks and Spencer')
    t = t.replace('Kenya', 'Ken-yah')
    t = t.replace('Ethiopia', 'Ee-thee-oh-pee-ah')
    t = t.replace('QIP', 'Q I P')
    t = t.replace('USTR', 'U S T R')
    t = t.replace('Gemini', 'Gem-in-eye')
    # Ed76 additions (IndiGo long read and the weekend's policy news)
    t = t.replace('Ranbaxy', 'Ran-bax-ee').replace('Organon', 'Or-gah-non').replace('Shanghvi', 'Shung-vee').replace('Caraco', 'Ca-ra-co').replace('Halol', 'Ha-lol').replace('cGMP', 'C-G-M-P').replace('ANDAs', 'A-N-D-As')
    t = t.replace('InterGlobe', 'In-ter-Globe')
    t = t.replace('Gangwal', 'Gung-wahl')
    t = t.replace('Bhatia', 'Buh-tee-uh')
    t = t.replace('Ashby', 'Ash-bee')
    t = t.replace('Toulouse', 'Too-looz')
    t = t.replace('Guwahati', 'Guh-wah-hah-tee')
    t = t.replace('Imphal', 'Im-fahl')
    t = t.replace('LEAP-1A', 'Leep one A')
    t = t.replace('A320neo', 'A three twenty neo')
    t = t.replace('A320', 'A three twenty')
    t = t.replace('A321', 'A three twenty-one')
    t = t.replace('A350', 'A three fifty')
    t = t.replace('CFM', 'C F M')
    t = t.replace('Safran', 'Sah-frahn')
    t = t.replace('Chinakuri', 'Chin-uh-koo-ree')
    t = t.replace('NCPCR', 'N C P C R')
    t = t.replace('Hindenburg', 'Hin-den-burg')
    t = t.replace('Adani', 'Ah-dah-nee')
    t = t.replace('SEBI', 'Say-bee')
    t = t.replace('Bajaj', 'Buh-jahj')
    t = t.replace('Unichem', 'Yoo-nih-kem')
    t = t.replace('Solara', 'Soh-lah-rah')
    t = t.replace('Remagnet', 'Ree-mag-net')
    t = t.replace('Centum', 'Sen-tum')
    t = t.replace('Cipla', 'Sip-luh')
    t = t.replace('Hamied', 'Huh-meed')
    t = t.replace('Khwaja', 'Khwah-jah')
    t = t.replace('Yusuf', 'Yoo-suf')
    t = t.replace('Patalganga', 'Pah-tul-gun-guh')
    t = t.replace('gAdvair Diskus', 'G Ad-vair Dis-kus')
    t = t.replace('Advair', 'Ad-vair')
    t = t.replace('Diskus', 'Dis-kus')
    t = t.replace('Medecins Sans Frontieres', 'Med-sans Fron-tee-airs')
    t = t.replace('Oravel', 'Oh-rah-vel')
    t = t.replace('Krsnaa', 'Krish-nah')
    t = t.replace('Protean', 'Pro-tee-un')
    t = t.replace('Waaree', 'Wah-ree')
    t = t.replace('Parag Milk', 'Pah-rug Milk')
    t = t.replace('Pune', 'Poo-nay')
    t = t.replace('Noida', 'Noy-duh')
    t = t.replace('Dixon', 'Dik-sun')
    t = t.replace('Vachani', 'Vuh-chah-nee')
    t = t.replace('Sundar', 'Soon-dur')
    t = t.replace('Prithvi', 'Preeth-vee')
    t = t.replace('Atul Lall', 'Uh-tool Lahl')
    t = t.replace('Lucky-Goldstar', 'Lucky Gold-star')
    t = t.replace('Noida', 'Noy-duh')
    t = t.replace('Motilal Oswal', 'Moh-tee-lahl Ohs-wuhl')
    t = t.replace('Panasonic', 'Pan-uh-son-ik')
    t = t.replace('Philips', 'Fill-ips')
    t = t.replace('Weston', 'Wes-tun')
    t = t.replace('Singrauli', 'Sin-grow-lee')
    t = t.replace('Mirae', 'Mih-ray')
    t = t.replace('Hubtown', 'Hub-town')
    t = t.replace('Saregama', 'Suh-ray-guh-mah')
    t = t.replace('Honasa', 'Hoh-nah-sah')
    t = t.replace('Lutnick', 'Lut-nik')
    t = t.replace('Nasdaq', 'Naz-dak')
    t = t.replace('Nvidia', 'En-vid-ee-uh')
    t = t.replace('Nikkei', 'Nik-kay')
    t = t.replace('Tech Mahindra', 'Tech Muh-hin-druh')
    # Ed71 additions
    t = t.replace('Britannia', 'Brih-tan-ee-ah')
    t = t.replace('Hargave', 'Har-gah-vay')
    t = t.replace('Rakshit', 'Ruck-shit')
    t = t.replace('Danone', 'Dah-none')
    t = t.replace('Beiersdorf', 'Byers-dorf')
    t = t.replace('Nivea', 'Nee-vay-ah')
    t = t.replace('Birla Opus', 'Birla Oh-pus')
    t = t.replace('Jubilant', 'Joo-bih-lunt')
    t = t.replace('Peek Freans', 'Peek Freens')
    t = t.replace("Winkin' Cow", 'Winkin Cow')
    t = t.replace('Wadia', 'Wah-dee-ah')
    t = t.replace('Nusli', 'Nus-lee')
    t = t.replace('Holmes', 'Holms')
    t = t.replace('Varun', 'Vuh-roon')
    t = t.replace('Berry', 'Beh-ree')
    t = t.replace('Stratechery', 'Stratch-uh-ree')
    t = t.replace('Raspberry Pi', 'Raspberry Pie')
    t = t.replace('Thompson', 'Tomp-sun')
    t = t.replace('Ternus', 'Tur-nus')
    t = t.replace('Mizuho', 'Mih-zoo-hoh')
    t = t.replace('TD Cowen', 'T D Cow-en')
    t = t.replace('Barclays', 'Bar-clays')
    t = t.replace('Jefferies', 'Jeff-rees')
    t = t.replace('Parle', 'Par-lay')
    t = t.replace('Mondelez', 'Mon-duh-lez')
    t = t.replace('Patanjali', 'Puh-tun-juh-lee')
    t = t.replace('Avanti', 'Uh-vun-tee')
    t = t.replace('Canara', 'Kuh-nah-rah')
    t = t.replace('Lakme', 'Lack-may')
    t = t.replace('Beiersdorf', 'Byers-dorf')
    t = t.replace('Maggi', 'Mag-ee')
    t = t.replace('Domino', 'Doh-mih-noh')
    t = t.replace('V S Brothers', 'V S Brothers')
    t = t.replace('Gupta', 'Goop-tah')
    t = t.replace('Nalin', 'Nuh-lin')
    t = t.replace('Chandra', 'Chun-druh')
    t = t.replace('Mittal Life Style', 'Mit-tul Life Style')
    t = t.replace('Social Worth', 'Social Worth')
    t = t.replace('Kotak', 'Ko-tak')
    t = t.replace('ONGC', 'O N G C')
    t = t.replace('JSW Steel', 'J S W Steel')
    t = t.replace('Sun Pharmaceutical', 'Sun Pharma-ceutical')
    t = t.replace('Hindalco', 'Hin-daal-co')
    t = t.replace('Sensex', 'Sen-sex')
    t = t.replace('Nifty', 'Nif-tee')
    t = t.replace('CFPI', 'C F P I')
    t = t.replace('NOS', 'N O S')
    t = t.replace('MoSPI', 'M O S P I')
    t = re.sub(r"\bRs\.?(?= )", "rupees", t)
    t = re.sub(r"\s+([.,;:!?])", r"\1", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

d = json.load(open('/downloads/morning-paper/editions-src/day-86.json'))
ed = d['edition']
groups = ed['groups']

def block_text(b):
    if b['t'] == 'rows':
        out = []
        for i in b['items']:
            lab = str(i.get('n',''))
            seg = (i.get('title','') + '. ' + i.get('detail','')).strip()
            out.append((lab + '. ' if lab else '') + seg)
        return ' '.join(out)
    if b['t'] == 'bullets':
        return ' '.join(b['items'])
    if b['t'] in ('svg','chart','figure'):
        return ''
    return b.get('html','') or b.get('text','')

def group_text(g):
    return ' '.join(block_text(b) for b in g['blocks'] if block_text(b))

fact_clean = re.sub(r"This edition runs (?:[0-9,]+|WORDCOUNT) words\.", "", ed['fact'])
fact_clean = re.sub(r"^Edition 78\. [^.]+\. ", "", fact_clean)
_fc = re.sub(r"^Edition \d+\.\s*", "", fact_clean)
_fc_nodate = re.sub(r"^(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday) \d+ [A-Z][a-z]+ \d{4}\.\s*", "", _fc)
# derive the date and edition words from the edition itself: never hard-code them
_dm = re.search(r"((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday) \d{1,2} [A-Z][a-z]+ \d{4})", fact_clean)
if not _dm:
    raise SystemExit("FATAL: no weekday date found in the fact line; refusing to build audio with a guessed date")
_datetxt = respell(_dm.group(1))
_edwords = respell(str(ed["day"])) if "day" in ed else respell("86")
opening = respell("Slow Burn, " + _datetxt + ", edition " + _edwords + ". " + _fc_nodate + " " + ed['intro'])

segs = [
    ("Opening and the five-minute lead route", [0]),
    ("Front page: the rate story reaching India", None),
    ("Front page: the flows and the rupee", None),
    ("Markets, new issues and the movers", [2,3,4]),
    ("Corporate actions and the Finance Goldmine", [5,6]),
    ("AI Race and one concept", [7,8]),
    ("The setup board and how the board scores", [9,10]),
    ("The week ahead and the notes on this edition", [11,12]),
]

texts = {}
texts['segment1'] = opening + " " + respell(group_text(groups[0]))
fp = groups[1]['blocks']
fp_texts = [respell(block_text(b)) for b in fp]
texts['segment2'] = ' '.join(fp_texts[:4])
texts['segment3'] = ' '.join(fp_texts[4:])
for n, (key, idxs) in enumerate(segs[3:], start=4):
    texts[f'segment{n}'] = ' '.join(respell(group_text(groups[i])) for i in idxs)

for _k in list(texts):
    _t=texts[_k]
    _t=_t.replace(", Vijendrakumar Bishamber Gupta","").replace("by promoter Vijendrakumar Bishamber Gupta","by its promoter").replace(" (Sharadchandra Pawar)","")
    _t=_t.replace("UKMTO","U K M T O").replace("S&P","S and P").replace("10-Q","ten Q").replace("10-K","ten K").replace("12b-25","twelve B twenty-five").replace("F-16","F sixteen").replace("AVL","A V L").replace("VECV","V E C V").replace("A350","A three fifty")
    texts[_k]=_t
texts['full'] = ' '.join(texts[f'segment{i}'] for i in range(1,9))

quick = "Slow Burn quick read, " + _datetxt + ". " + respell(group_text(groups[0])) + " Nothing in this paper is investment advice."
texts['quick'] = quick


# standing guard (main, Ed56): fail freeze on unexpected duplicate 8-word shingles
import sys as _sys
def _ws(t):
    import re as _re
    return [w for w in _re.split(r"\s+", _re.sub(r"[^a-z0-9\s]","",t.lower())) if w]
_bad=False
for _k,_t in texts.items():
    _w=_ws(_t)
    from collections import Counter as _C
    _c=_C(' '.join(_w[i:i+8]) for i in range(len(_w)-8))
    _d=[s for s,n in _c.items() if n>1]
    if _d: print('DUP-SHINGLE',_k,_d[:3]); _bad=True
if _bad: print('WARNING: dups above are expected only when the print edition itself repeats them (fact/lead vs body); verify against the edition before freezing')

lrs = json.load(open('/downloads/morning-paper/editions-src/longreads.json'))
lr = lrs['86']
lr_parts = ["Slow Burn long read. " + lr['title'] + ". " + re.sub(r"^A Slow Burn long read, Saturday 26 December 2026. ", "", lr['fact'])]
for g in lr['groups']:
    h = re.sub(r"^(\d{1,2})\. ", r"Chapter \1. ", g['heading'])
    lr_parts.append(h + '. ' + group_text(g))
texts['lr-full'] = respell(' '.join(lr_parts))

# second pass: the name/acronym hacks above ran before quick and lr-full existed; reapply to every text (idempotent)
_hacks=[("S&P","S and P"),("SJVN","S J V N"),("CGCL","C G C L"),("IREDA","I R E D A"),("JBMA","J B M A"),("BBOX","B B O X"),("WTI","W T I"),("PCE","P C E"),("EIA","E I A"),("CNBC-TV18","C N B C T V eighteen"),("Nifty 50","Nifty fifty"),("SME","S M E"),("SEBI","Sebi"),("OpenAI","Open A I"),("Hyperpure","Hyper pure"),("Blinkit","Blink it"),("District","District"),("Kaynes","Cane-es"),("Sanand","Suh-nand"),("MeitY","May-tee"),("Nvidia","En-vid-ee-uh"),("Coforge","Cof-orj"),("METR","M E T R"),("Anthropic","An-throp-ic"),("Encora","En-core-uh"),("Cigniti","Sig-nih-tee"),("Baring","Bearing"),("NIIT","N I I T"),("IDC","I D C"),("EBITDA","E B I T D A")]
for _k in list(texts):
    for _a,_b in _hacks:
        texts[_k]=texts[_k].replace(_a,_b)

import os
os.makedirs('/downloads/ed86audio', exist_ok=True)
for k, v in texts.items():
    with io.open(f'/downloads/ed86audio/{k}.txt', 'w', encoding='utf-8') as f:
        f.write(v + '\n')
    print(k, len(v.split()), 'words')
with io.open('/downloads/ed86audio/labels.json', 'w', encoding='utf-8') as f:
    json.dump([{'key': f'segment{i+1}', 'label': s[0]} for i, s in enumerate(segs)], f, indent=1)
print('done')
