#!/usr/bin/env python3
import sys
from weasyprint import HTML

CSS = """
@page { size: Letter; margin: 0.55in 0.75in 0.6in 0.75in; }
body { margin: 0; font-family: "Liberation Serif", serif; font-size: 10.5pt; line-height: 1.42; color: #111; text-align: justify; }
h1 { font-size: 26pt; text-align: center; font-weight: bold; margin: 0 0 2pt 0; }
.contact { text-align: center; font-size: 9.5pt; margin-bottom: 14pt; }
h2 { font-family: "Liberation Sans", sans-serif; font-size: 10pt; font-weight: bold; letter-spacing: 1.6pt;
     text-transform: uppercase; margin: 10pt 0 5pt 0; padding-bottom: 3pt; border-bottom: 0.75pt solid #111; }
p { margin: 0 0 4pt 0; }
.job { margin-bottom: 7pt; }
.jobhead { display: flex; justify-content: space-between; margin: 0; }
.jobhead .co { font-weight: bold; font-size: 11pt; }
.jobhead .loc { font-size: 9.5pt; }
.role { font-style: italic; margin: 0 0 3pt 0; }
ul { margin: 2pt 0 4pt 0; padding-left: 16pt; }
li { margin-bottom: 1pt; }
.early p { margin: 0; }
.early .jobhead { margin-top: 2pt; }
.awards { margin-top: 4pt; }
.line { margin: 0 0 2pt 0; }
.iron { margin-top: 6pt; }
"""

def job(company, loc, role, bullets):
    b = "".join(f"<li>{x}</li>" for x in bullets)
    return (f'<div class="job"><p class="jobhead"><span class="co">{company}</span>'
            f'<span class="loc">{loc}</span></p><p class="role">{role}</p><ul>{b}</ul></div>')

html = """<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Rafael Ren\u00f3 - Resume</title><meta name="author" content="Rafael Ren\u00f3">
<style>""" + CSS + """</style></head><body>
<h1>Rafael Ren\u00f3</h1>
<p class="contact">Westfield, NJ&nbsp; |&nbsp; (201) 744-0240&nbsp; |&nbsp; rafatreno@gmail.com&nbsp; |&nbsp; linkedin.com/in/rafaelreno</p>

<h2>Professional Summary</h2>
<p>Corporate banker with 15+ years managing relationships with multinational and large corporate clients across the U.S. and Brazil, delivering integrated solutions across risk management, deposits, lending and trade finance. Most recently at ANZ in New York, covered multinational corporates for FX and interest-rate hedging, helped grow annual corporate FX revenue from approximately US$2.4M to US$4.8M and originated over US$3B in corporate deposits. Previously at MUFG in Sao Paulo, structured cross-border loans and hedges for multinational groups, led a corporate sales team of eight and helped grow annual Markets Products revenue from US$2M to US$40M+. At HSBC, managed 200+ corporate relationships across FX, rates, deposits, lending and trade finance. Works as a trusted advisor to CFOs, treasurers and finance teams, partnering with product specialists, trading desks and international offices to develop and execute client strategies. Quantitative foundation from a Master\u2019s in Applied Mathematics; native Portuguese speaker with fluent English and proficient Spanish.</p>

<h2>Professional Experience</h2>
""" + \
job("ANZ Bank", "New York, NY, Oct 2024 \u2013 Oct 2026", "Associate Director, Corporate Sales \u2013 Global Markets", [
 "Covered multinational corporate clients for FX and interest-rate risk management, building trusted-advisor relationships with treasury and finance decision makers.",
 "Helped grow annual corporate FX revenue from approximately US$2.4M to US$4.8M through origination and execution of client hedging strategies.",
 "Originated over US$3B in corporate deposits, in partnership with relationship coverage and asset-liability management.",
 "Delivered integrated solutions with product partners, trading desks and international offices, including an AUD/USD cross-currency swap that aligned an AUD bond issue with the client\u2019s USD funding needs; received Deal of the Quarter recognition in December 2024.",
 "Coordinated client onboarding, ISDA and collateral documentation, trading limits and pre-trade checks."]) + \
job("PMC Treasury", "New York, NY, Sep 2022 \u2013 Sep 2023", "Risk Management Consultant", [
 "Advised corporate and private equity clients on FX and interest-rate hedging across project finance, acquisition financing, refinancing and M&amp;A, identifying risk-management needs early in each financing.",
 "Advised on liability management for a 10-year project financing involving 12 banks, including a deal-contingent interest-rate hedge that delivered US$10M+ in client savings.",
 "Led competitive hedge-provider selection among bank counterparties and negotiated pricing, execution, ISDA/CSA documentation, credit and collateral terms on behalf of clients.",
 "Built valuation models for FX, interest-rate, inflation and commodity exposures for hedge design, pricing and execution."]) + \
job("Delta National Bank", "New York, NY, Feb 2022 \u2013 Sep 2022", "Private Banking \u2013 Portfolio Manager", [
 "Managed a US$150M+ multi-asset portfolio for approximately 40 high-net-worth clients, monitoring performance and risk exposures."]) + \
job("MUFG Bank", "Sao Paulo, Brazil, Aug 2011 \u2013 Aug 2021", "Global Markets \u2013 Structuring and Sales", [
 "Led a corporate sales team of eight covering multinational groups and large Latin American corporates from Sao Paulo, building the FX and rates business as annual Markets Products revenue grew from US$2M to US$40M+.",
 "Structured cross-border loans and associated FX and interest-rate hedges for multinational clients and their Brazilian operations, coordinating corporate banking, product specialists and international offices.",
 "Originated hedges tied to acquisition financing, capital markets issuance and liability management, working directly with CFOs and treasurers.",
 "Owned business P&amp;L, budgeting and forecasting, with monthly performance reporting to senior management.",
 "Built derivatives pricing and risk tools and co-developed valuation and hedge-accounting methods with Risk."]) + \
"""<div class="job"><p class="jobhead"><span class="co">HSBC Bank</span><span class="loc">Sao Paulo, Brazil, Jan 2005 \u2013 Aug 2011</span></p>
<p class="role">Corporate Treasury Sales \u2013 Global Markets (2007\u20132011)</p><ul>
<li>Managed 200+ corporate relationships across FX, interest rates, deposits, lending and trade finance, originating and executing treasury business across products.</li>
<li>Developed a loan and FX pricing system adopted by more than 1,000 branches.</li>
<li>Used corporate financial statements to assess client exposures and partnered with Corporate Banking and Global Markets to align financing and risk-management solutions with business needs.</li></ul>
<p class="role">Business Control and Financial Planning \u2013 Retail Banking (2005\u20132007)</p><ul>
<li>Monitored retail product-line performance, prepared budgets and forecasts, and consolidated management reports for the branch network.</li></ul></div>

<h2>Earlier Experience</h2>
<div class="early">
<p class="jobhead"><span class="co">Lloyds TSB</span><span class="loc">Sao Paulo, Brazil, Jan 2004 \u2013 Jan 2005</span></p>
<p class="role">Treasury Middle Office, Business Control</p>
<p class="jobhead"><span class="co">Novartis Biociencias</span><span class="loc">Sao Paulo, Brazil, Jan 2002 \u2013 Jan 2004</span></p>
<p class="role">Sales and Financial Controls Intern, Generics</p>
</div>

<h2>Education</h2>
<p class="line"><b>Master\u2019s in Applied Mathematics</b>, Escola Politecnica, Universidade de Sao Paulo (Poli-USP)</p>
<p class="line"><b>Bachelor\u2019s in Mathematics</b>, Pontificia Universidade Catolica de Sao Paulo (PUC-SP)</p>
<p class="line"><b>Bachelor\u2019s in Business</b>, Universidade Cruzeiro do Sul (UNICSUL)</p>

<h2>Skills and Languages</h2>
<p class="line"><b>Client coverage:</b> Portfolio relationship management for multinational and large corporate clients; client strategy and account planning; origination and execution support; cross-selling of integrated solutions; client onboarding</p>
<p class="line"><b>Products and solutions:</b> FX and interest rate risk management; cross-currency swaps; deposits and lending; trade finance; cross-border financing; financing and liability management</p>
<p class="line"><b>Technology:</b> Excel, VBA, Python and SQL; pricing and valuation model development</p>
<p class="line"><b>Languages:</b> Portuguese (native), English (fluent), Spanish (proficient)</p>

<h2>Awards</h2>
<p class="awards">ANZ Best Deal Award, March 2025 \u00b7 MUFG President\u2019s Award, June 2021 \u00b7 MUFG Excellence Award, May 2015</p>
<p class="iron">IRONMAN 70.3 Florianopolis 2019 and 2020, New York 2023, Boulder 2025 \u00b7 New York City Marathon 2022</p>
</body></html>"""

out = sys.argv[1]
HTML(string=html).write_pdf(out)
print("wrote", out)
