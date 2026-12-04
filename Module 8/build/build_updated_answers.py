"""Build 'Updated Module 8 Answers.docx' — answers laid out in Suhayl's own copy-paste style
(Arial 11, bold, #2F5496; formula / givens / Therefore: / working lines / conclusion sentence).
Does NOT touch the earlier Workbook Answers set. All figures re-verified 04-Dec-2026."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = Path(__file__).resolve().parent.parent / "assignment" / "Updated Module 8 Answers.docx"
BLUE = RGBColor(0x2F, 0x54, 0x96)

doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(2)
st = doc.styles["Normal"]
st.font.name = "Arial"
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(0)
st.paragraph_format.space_before = Pt(0)


def para(text="", bold=False, color=None, size=11, italic=False, after=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = "Arial"
        if color:
            r.font.color.rgb = color
    return p


def question(num, text, marks):
    para()
    para(f"{num}   {text}" + (f"   ({marks})" if marks != "" else ""), size=9, color=RGBColor(0x59, 0x59, 0x59))
    para()


def answer(block):
    """block: multi-line string; blank lines kept as blank paragraphs."""
    for line in block.strip("\n").split("\n"):
        para(line.strip(), bold=True, color=BLUE)


def heading(text):
    p = para(text, bold=True, size=14, after=4)
    return p


# ------------------------------------------------------------------ title
heading("Updated Module 8 Answers")
para("FMP Module 8 — Financial Calculations & Instrument Evaluations · S. O'Brien", size=9,
     color=RGBColor(0x59, 0x59, 0x59))
para("Each answer below is in the same layout as 2.1–2.3. Copy the blue text straight into the "
     "matching 'answer here' box. The grey line above each block is the question, for reference only. Calculator lines are for the HP10bII+: clear first (orange shift, C ALL), set P/YR=1, money paid out is negative. A minus sign on the answer only means cash going out; write the answer as a positive amount.",
     size=9, italic=True, color=RGBColor(0x59, 0x59, 0x59), after=6)

# ------------------------------------------------------------------ Q1 check
heading("QUESTION 1 — answer check [40]")
para("All 40 ticks in your workbook were re-checked and are correct. For reference:", size=9,
     italic=True, color=RGBColor(0x59, 0x59, 0x59), after=4)
q1 = [
    ("1.1", "A", "R14 693", "N=5, I/YR=8, PV=-10000, PMT=0 -> FV=14 693.28"),
    ("1.2", "B", "R11 171", "N=10, I/YR=6, FV=20000, PMT=0 -> PV=-11 167.90 (closest option)"),
    ("1.3", "C", "4.01%", "(1000000-980000)/1000000x365/182=4.01%"),
    ("1.4", "C", "R1 079.85", "N=5, I/YR=8, PMT=100, FV=1000 -> PV=-1 079.85"),
    ("1.5", "B", "12.5%", "ROA=1/8=12.5%"),
    ("1.6", "C", "20.0%", "ROE=1/5=20%"),
    ("1.7", "C", "10.0%", "(63-60+3)/60=10%"),
    ("1.8", "B", "264.4%", "Gain 37000x0.05=R1 850; margin 7%x39 960=R2 797.20; 66.1% x 4=264.6% (closest option)"),
    ("1.9", "C", "7.5%", "(0.5x10%)+(0.5x5%)=7.5%"),
    ("1.10", "B", "25%", "(10%-6%)/16%=0.25"),
    ("1.11", "C", "R10 137.96", "P/YR=12: N=240, I/YR=10.5, PV=1000000, FV=0 -> PMT=-9 983.80; C is the study guide's answer and the closest option"),
    ("1.12", "B", "R1.20 gain", "N=30, I/YR=3, PMT=2.5, FV=100 -> PV=-90.20; 91.40-90.20=R1.20"),
    ("1.13", "C", "9.501%", "(1+0.0905x87/360)^(365/87)-1=9.501%"),
    ("1.14", "C", "10.53%", "5000/95000x360/180=10.53%"),
    ("1.15", "B or D", "0.15%", "0.5x120x(0.005)^2=0.0015=0.15% (B and D are the same answer)"),
    ("1.16", "B or C", "R700", "100x(100-90-3)=R700 (B and C are the same answer)"),
    ("1.17", "A", "R40.49", "40x(1.05)^0.25=R40.49"),
    ("1.18", "B", "R106.18", "100xe^0.06=R106.18"),
    ("1.19", "A", "0.1438/0.1440", "1/6.9575 and 1/6.9525, sides swapped"),
    ("1.20", "C", "R1.37 million", "CF0=-10, CF1=3 (x5 with Nj), I/YR=10 -> NPV=1.37 million"),
    ("1.21", "B", "1.25x", "10/8=1.25 times (asset turnover)"),
    ("1.22", "C", "24%", "8%x3.0=24%; no debt so ROE=ROA"),
    ("1.23", "C", "16.67%", "10%/(1-0.40)=16.67%"),
    ("1.24", "C", "12%", "N=3, PV=-90.393, PMT=8, FV=100 -> I/YR=12"),
    ("1.25", "C", "0.6453", "0.62xe^(0.07-0.05)x2=0.6453"),
    ("1.26", "B", "0.03%", "0.5x68.33x(0.003)^2=0.0307%"),
    ("1.27", "B", "-2.7953%", "-9.42x0.003+0.000307=-2.7953%"),
    ("1.28", "B", "R3", "(55-50)-2=R3"),
    ("1.29", "C", "20%", "10/50=20%"),
    ("1.30", "C", "1.2", "12/10=1.2"),
    ("1.31", "C", "7.48%", "60/802.07=7.48%"),
    ("1.32", "C", "R448.15", "P/YR=12: N=60, I/YR=8, PV=22102, FV=0 -> PMT=-448.15"),
    ("1.33", "C", "R5.75", "45.75-40=R5.75"),
    ("1.34", "B", "R1 and R5", "41-40=R1; 6-1=R5"),
    ("1.35", "B", "R7.70", "10.50-2.80=R7.70"),
    ("1.36", "C", "16.67%", "10%/(1-0.40)=16.67%"),
    ("1.37", "B", "Actual/365", "Sterling uses Actual/365"),
    ("1.38", "B", "4.7653%", "4.7%x365/360=4.7653%"),
    ("1.39", "C", "USD 1 000", "100000x0.01=1 000"),
    ("1.40", "C", "0.15", "0.5x120x(0.005)^2=0.0015=0.15%"),
]
t = doc.add_table(rows=1, cols=4)
t.style = "Table Grid"
for i, h in enumerate(["Q", "Tick", "Answer", "Check"]):
    c = t.rows[0].cells[i]
    c.text = ""
    r = c.paragraphs[0].add_run(h)
    r.bold = True
    r.font.size = Pt(9)
for row in q1:
    cells = t.add_row().cells
    for i, v in enumerate(row):
        r = cells[i].paragraphs[0].add_run(v)
        r.font.size = Pt(9)
        if i in (1, 2):
            r.bold = True
            r.font.color.rgb = BLUE
for row in t.rows:
    for i, w in enumerate([Cm(1.2), Cm(1.6), Cm(3.0), Cm(11.2)]):
        row.cells[i].width = w

doc.add_page_break()
heading("QUESTION 2 [115]")

# ------------------------------------------------------------------ Q2
question("2.1", "Happy Harry — R10,000 for 18 years at 6%. Amount on 18th birthday?", 5)
answer("""
FV=PVx(1+r)^n

PV = R10 000
r=6%(0.06)
n=18years

Therefore:

FV=10000x(1+0.06)^18
FV=10000x2.854339
FV=R28 543.39

Financial calculator (HP10bII+):
P/YR=1, END mode
N=18
I/YR=6
PV=-10000
PMT=0
Press FV = 28 543.39

Therefore she will have R28 543.39 on her 18th Birthday
""")

question("2.2", "Rudy — R15,000 needed in 20 years at 7%. Deposit today?", 5)
answer("""
PV=FV/(1+r)^n

FV = R15 000
r=7%(0.07)
n=20years

Therefore:

PV=15000/(1+0.07)^20
PV=15000/3.869684
PV=R3 876.29

Financial calculator (HP10bII+):
P/YR=1, END mode
N=20
I/YR=7
FV=15000
PMT=0
Press PV = -3 876.29

Therefore Rudy will have to deposit R3 876.29 today.
""")

question("2.3", "Annuity — R100 a month for 15 years at 0.75% a month. Amount accumulated?", 5)
answer("""
FVA=PMTx[(1+i)^n-1]/i

PMT = R100
i=0.75%(0.0075)
n=15years = 180 months

Therefore:

FVA=100x[(1+0.0075)^180-1]/0.0075
FVA=100x(3.838043-1)/0.0075
FVA=100x378.4058
FVA=R37 840.58

Financial calculator (HP10bII+):
P/YR=1, END mode
N=180
I/YR=0.75
PV=0
PMT=-100
Press FV = 37 840.58

Therefore the amount accumulated after 15 years will be R37 840.58
""")

question("2.4", "R10,000 in five years' time at 10% per annum. Present value?", 7)
answer("""
PV=FV/(1+r)^n

FV = R10 000
r=10%(0.10)
n=5years

Therefore:

PV=10000/(1+0.10)^5
PV=10000/1.610510
PV=R6 209.21

Check: 6209.21x(1.10)^5 = R10 000.00

Financial calculator (HP10bII+):
P/YR=1, END mode
N=5
I/YR=10
FV=10000
PMT=0
Press PV = -6 209.21

Therefore the present value of the R10 000 is R6 209.21 today.
""")

question("2.5", "R140,000 in 13 years at 14%. Deposit today?", 2)
answer("""
PV=FV/(1+r)^n

FV = R140 000
r=14%(0.14)
n=13years

Therefore:

PV=140000/(1+0.14)^13
PV=140000/5.492411
PV=R25 489.71

Financial calculator (HP10bII+):
P/YR=1, END mode
N=13
I/YR=14
FV=140000
PMT=0
Press PV = -25 489.71

Therefore I must deposit R25 489.71 today.
""")

question("2.6", "Years for R136,000 to grow to R468,000 at 8%?", 2)
answer("""
FV=PVx(1+r)^n (solve for n)

PV = R136 000
FV = R468 000
r=8%(0.08)

Therefore:

Financial calculator (HP10bII+):
P/YR=1, END mode
I/YR=8
PV=-136000
PMT=0
FV=468000
Press N = 16.06

Check: 136000x(1.08)^16.06 ≈ R468 000

Therefore it will take 16.06 years (about 16 years) for R136 000 to grow to R468 000.
""")

question("2.7", "Rate for R137,000 to grow to R475,000 in 14 years?", 2)
answer("""
r=(FV/PV)^(1/n)-1

PV = R137 000
FV = R475 000
n=14years

Therefore:

r=(475000/137000)^(1/14)-1
r=(3.467153)^0.071429-1
r=1.092873-1
r=0.092873
r=9.29%

Financial calculator (HP10bII+):
P/YR=1, END mode
N=14
PV=-137000
PMT=0
FV=475000
Press I/YR = 9.29

Therefore R137 000 must be invested at 9.29% per year to grow to R475 000 in 14 years.
""")

question("2.8", "Borrow R389,000, 25 equal annual instalments (end of year) at 14%. Annual payment?", 2)
answer("""
PMT=PVxi/[1-(1+i)^-n]

PV = R389 000
i=14%(0.14)
n=25years

Therefore:

PMT=389000x0.14/[1-(1+0.14)^-25]
PMT=54460/(1-0.037790)
PMT=54460/0.962210
PMT=R56 598.88

Financial calculator (HP10bII+):
P/YR=1, END mode
N=25
I/YR=14
PV=389000
FV=0
Press PMT = -56 598.88

Therefore the annual payments will be R56 598.88
""")

question("2.9", "Retirement — deposits for 33 years at 12%; withdraw R180,000 at the beginning of each of 27 "
         "years at 6%; R2,500,000 left at death. Equal annual deposit?", 5)
answer("""
Step 1: PV at retirement of the withdrawals (annuity due at 6%)

PVAdue=PMTx[1-(1+r)^-n]/rx(1+r)

PMT = R180 000
r=6%(0.06)
n=27years

PVAdue=180000x[1-(1+0.06)^-27]/0.06x(1+0.06)
PVAdue=180000x13.210534x1.06
PVAdue=R2 520 569.91

Step 2: PV at retirement of the R2 500 000 left at death

PV=FV/(1+r)^n
PV=2500000/(1+0.06)^27
PV=2500000/4.822346
PV=R518 419.88

Step 3: Total needed at retirement (year 33)

FV=2520569.91+518419.88
FV=R3 038 989.79

Financial calculator (HP10bII+):
Steps 1 to 3 in one go: BEGIN mode (orange shift, BEG/END)
N=27
I/YR=6
PMT=180000
FV=2500000
Press PV = -3 038 989.79

Step 4: Equal annual deposits at 12% (end of each year)

PMT=FVxi/[(1+i)^n-1]

FV = R3 038 989.79
i=12%(0.12)
n=33years

Therefore:

PMT=3038989.79x0.12/[(1+0.12)^33-1]
PMT=364678.77/(42.091533-1)
PMT=364678.77/41.091533
PMT=R8 874.79

Financial calculator (HP10bII+):
Switch back to END mode (orange shift, BEG/END)
N=33
I/YR=12
PV=0
FV=3038989.79
Press PMT = -8 874.79

Therefore I must deposit R8 874.79 at the end of each year for the next 33 years.
""")

question("2.10", "Duration — price R82; R83.50 if rates fall 30bp; R80.75 if rates rise 30bp.", 5)
answer("""
Duration=(V- - V+)/(2xV0xΔy)

V- = R83.50 (price if rates fall)
V+ = R80.75 (price if rates rise)
V0 = R82
Δy=30bp(0.003)

Therefore:

Duration=(83.50-80.75)/(2x82x0.003)
Duration=2.75/0.492
Duration=5.59

Therefore the duration of the bond is 5.59. This means that for every 1% (100bp) change in interest rates the bond's price will change by about 5.59% in the opposite direction.
""")

question("2.11", "Trudeau — stock rose from $27 to $40 and paid a $1 dividend. Rate of return?", 5)
answer("""
Rate of return=(P1-P0+D1)/P0

P0 = $27
P1 = $40
D1 = $1

Therefore:

Rate of return=(40-27+1)/27
Rate of return=14/27
Rate of return=0.5185
Rate of return=51.85%

Capital gain = 13/27 = 48.15%
Dividend yield = 1/27 = 3.70%

Therefore the rate of return to the stockholder is 51.85%
""")

question("2.12", "Trudeau — following year dividend $1.40, stock fell from $40 to $24. Rate of return?", 5)
answer("""
Rate of return=(P1-P0+D1)/P0

P0 = $40
P1 = $24
D1 = $1.40

Therefore:

Rate of return=(24-40+1.40)/40
Rate of return=-14.60/40
Rate of return=-0.365
Rate of return=-36.5%

Capital loss = -16/40 = -40%
Dividend yield = 1.40/40 = 3.5%

Therefore the stockholder made a loss of 36.5% in the following year.
""")

question("2.13", "After-tax profit margin 8%, asset turnover 3.0 times, no debt. ROA and ROE?", 8)
answer("""
ROA=Profit marginxAsset turnover
ROE=ROA/(1-Debt/Total assets)

Profit margin=8%(0.08)
Asset turnover=3.0 times
Debt/Total assets=0

Therefore:

ROA=0.08x3.0
ROA=0.24
ROA=24%

ROE=0.24/(1-0)
ROE=0.24/1
ROE=24%

Therefore the return on assets is 24% and the return on equity is 24%. They are the same because the firm has no debt, so all its assets are financed by equity.
""")

question("2.14", "ROA 10% and a 40% debt to total assets ratio. ROE?", 5)
answer("""
ROE=ROA/(1-Debt/Total assets)

ROA=10%(0.10)
Debt/Total assets=40%(0.40)

Therefore:

ROE=0.10/(1-0.40)
ROE=0.10/0.60
ROE=0.1667
ROE=16.67%

Therefore the return on equity will be 16.67%
""")

question("2.15", "Net income/sales 6%; sales/total assets 2.5x; debt/total assets 25%. ROA and ROE?", 7)
answer("""
ROA=Profit marginxAsset turnover
ROE=ROA/(1-Debt/Total assets)

Profit margin=6%(0.06)
Asset turnover=2.5 times
Debt/Total assets=25%(0.25)

Therefore:

ROA=0.06x2.5
ROA=0.15
ROA=15%

ROE=0.15/(1-0.25)
ROE=0.15/0.75
ROE=0.20
ROE=20%

Therefore the return on assets is 15% and the return on equity is 20%
""")

question("2.16", "Dividend 900 last year, next year 10% higher, sell at 11,000 at year end, required return 15%. "
         "Value (DDM)?", 5)
answer("""
P0=(D1+P1)/(1+r)

D0 = 900
D1=900x(1+0.10)=990
P1 = 11 000
r=15%(0.15)

Therefore:

P0=(990+11000)/(1+0.15)
P0=11990/1.15
P0=10 426.09

Financial calculator (HP10bII+):
P/YR=1, END mode
N=1
I/YR=15
PMT=0
FV=11990
Press PV = -10 426.09

Therefore the value of the stock is 10 426.09
""")

question("2.17", "Hold for 2 years — dividend grows at 10%, sell at 11,500 after two years, required return 15%. "
         "Value (DDM)?", 7)
answer("""
P0=D1/(1+r)^1+(D2+P2)/(1+r)^2

D1=900x(1+0.10)=990
D2=990x(1+0.10)=1 089
P2 = 11 500
r=15%(0.15)

Therefore:

P0=990/(1+0.15)^1+(1089+11500)/(1+0.15)^2
P0=990/1.15+12589/1.3225
P0=860.87+9519.09
P0=10 379.96

Financial calculator (HP10bII+):
Cash flow (CF) keys:
CF0=0
CF1=990
CF2=12589 (1089+11500)
I/YR=15
Press NPV (orange shift, PRC) = 10 379.96

Therefore the value of the stock over a two-year holding period is 10 379.96
""")

question("2.18", "Dividend paid 820c, growth 1% a year, required return 8%. Fair price (Gordon Growth Model)?", 7)
answer("""
P0=D1/(r-g)

D0 = 820c
g=1%(0.01)
r=8%(0.08)

D1=D0x(1+g)
D1=820x(1+0.01)
D1=828.20c

Therefore:

P0=828.20/(0.08-0.01)
P0=828.20/0.07
P0=11 831.43c

Therefore the fair price of the share is 11 831.43c (R118.31)
""")

question("2.19", "Based on the current market price shown, should the investor consider buying?", 4)
answer("""
Fair price (Gordon Growth Model) = 11 831.43c
Current market price = 10 781c

Difference=11831.43-10781
Difference=1 050.43c

Upside=1050.43/10781
Upside=9.74%

Therefore the investor should consider buying the share. The market price of 10 781c is about 9.7% below the fair price of 11 831.43c, so the share is undervalued and at today's price she should earn more than her 8% required return.

However, the share price has been falling since February, so she should first check whether the market is reacting to bad news about the company. The fair price is also very sensitive to the inputs: if her required return were 9% instead of 8%, the fair price would drop to R103.53, which is below the market price.
""")

question("2.20", "Value of a R1000 par, 5-year, 6% annual coupon bond at a discount rate of 4% (show calculations)", "6")
answer("""
P=C/(1+r)^1+C/(1+r)^2+C/(1+r)^3+C/(1+r)^4+(C+F)/(1+r)^5

C=6%xR1000=R60
F = R1 000
r=4%(0.04)
n=5years

Therefore:

P=60/(1.04)^1+60/(1.04)^2+60/(1.04)^3+60/(1.04)^4+1060/(1.04)^5
P=57.6923+55.4734+53.3398+51.2883+871.2427
P=1089.0364
P=R1 089.04

Financial calculator (HP10bII+):
P/YR=1, END mode
N=5
I/YR=4
PMT=60
FV=1000
Press PV = -1 089.04

Therefore at 4% the bond is worth R1 089.04 (premium, because the discount rate is below the 6% coupon)
""")

question("2.20", "… discount rate of 6%", "")
answer("""
r=6%(0.06)

Therefore:

P=60/(1.06)^1+60/(1.06)^2+60/(1.06)^3+60/(1.06)^4+1060/(1.06)^5
P=56.6038+53.3998+50.3772+47.5256+792.0937
P=1000.0000
P=R1 000.00

Financial calculator (HP10bII+):
Keep N=5, PMT=60, FV=1000
I/YR=6
Press PV = -1 000.00

Therefore at 6% the bond is worth R1 000.00 (par, because the discount rate equals the 6% coupon)
""")

question("2.20", "… discount rate of 7%", "")
answer("""
r=7%(0.07)

Therefore:

P=60/(1.07)^1+60/(1.07)^2+60/(1.07)^3+60/(1.07)^4+1060/(1.07)^5
P=56.0748+52.4063+48.9779+45.7737+755.7654
P=958.9980
P=R959.00

Financial calculator (HP10bII+):
Keep N=5, PMT=60, FV=1000
I/YR=7
Press PV = -959.00

Therefore at 7% the bond is worth R959.00 (discount, because the discount rate is above the 6% coupon)
""")

question("2.21", "Bond with a 10-year duration, but the investor plans to sell in 5 years to buy a house. What risk?", 2)
answer("""
The investor is taking on interest rate risk (price risk). Because the 5-year holding period is shorter than the bond's 10-year duration, the price effect outweighs the reinvestment effect. If interest rates rise before the sale, the bond's price will fall and the investor may have to sell at a capital loss, leaving less money for the house.
""")

question("2.22", "Duration — price R82; R83.50 if rates fall 30bp; R80.75 if rates rise 30bp.", 3)
answer("""
Duration=(V- - V+)/(2xV0xΔy)

V- = R83.50
V+ = R80.75
V0 = R82
Δy=30bp(0.003)

Therefore:

Duration=(83.50-80.75)/(2x82x0.003)
Duration=2.75/0.492
Duration=5.59

Therefore the duration of the bond is 5.59
""")

question("2.23", "100 shares at R40 on a 50% initial margin; price rises to R55. % gain on initial equity?", 5)
answer("""
% gain=Gain/Initial equity

Purchase value=100xR40=R4 000
Initial equity=50%x4000=R2 000
Borrowed=4000-2000=R2 000
Value at R55=100xR55=R5 500

Therefore:

Gain=5500-4000
Gain=R1 500

% gain=1500/2000
% gain=0.75
% gain=75%

Therefore the gain on the initial equity is 75%, double the 37.5% (15/40) gain without margin, because the 50% margin gives 2 times leverage.
""")

question("2.24", "200 shares at R18, sold after a year at R22; commission R0.40/share; leverage ratio 3; "
         "dividend R0.60/share; call money rate 6%. One-year return?", 6)
answer("""
Return=(Ending equity-Initial investment)/Initial investment

Purchase price=200xR18=R3 600
Own equity=3600/3=R1 200
Borrowed=3600-1200=R2 400
Commission=200xR0.40=R80
Initial investment=1200+80=R1 280

Sale proceeds=200xR22=R4 400
Dividends=200xR0.60=R120
Margin interest=2400x6%=R144
Loan repaid=R2 400

Ending equity=4400+120-2400-144
Ending equity=R1 976

Therefore:

Return=(1976-1280)/1280
Return=696/1280
Return=0.5438
Return=54.38%

Therefore the investor makes a one-year return of 54.38% on the investment.
""")

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print("saved", OUT)
