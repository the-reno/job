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
<p>FX markets professional with 15+ years of experience across the U.S. and Brazil, focused on FX products, pricing and execution mechanics and the cross-border flows behind corporate payments, funding and hedging. Deep product knowledge across spot, forwards, options, NDFs, swaps and cross-currency swaps, traded in local and offshore markets under different regulatory regimes. At HSBC, designed and built a loan and FX pricing system adopted by more than 1,000 branches, standardizing FX and loan pricing across the branch network. At MUFG, structured cross-border loans and hedges across multiple currencies and built derivatives pricing, valuation and risk tools. Builds pricing, valuation, reporting and workflow tools in Excel, VBA, Python and SQL. Corporate FX coverage at ANZ and HSBC adds the end-user perspective on corporate treasury payment and liquidity workflows. Master\u2019s in Applied Mathematics.</p>

<h2>Professional Experience</h2>
""" + \
job("ANZ Bank", "New York, NY, Oct 2024 \u2013 Oct 2026", "Associate Director, Corporate Sales \u2013 Global Markets", [
 "Executed FX and interest-rate hedging for multinational corporates across spot, forwards, options and swaps, working with trading desks, product specialists and international offices on pricing, execution and pre-trade controls.",
 "Supported an AUD/USD cross-currency swap that aligned an AUD bond issue with the client\u2019s USD funding needs; received Deal of the Quarter recognition in December 2024.",
 "Coordinated client onboarding, ISDA and collateral documentation, trading limits and pre-trade checks to support derivatives execution.",
 "Helped grow annual corporate FX revenue from approximately US$2.4M to US$4.8M and originated over US$3B in corporate deposits, in partnership with relationship coverage and asset-liability management."]) + \
job("PMC Treasury", "New York, NY, Sep 2022 \u2013 Sep 2023", "Risk Management Consultant", [
 "Built valuation models for FX, interest-rate, inflation and commodity exposures to inform hedge design, pricing and execution.",
 "Ran competitive hedge-provider selection and negotiated pricing, execution and ISDA/CSA documentation, credit and collateral terms; advised on the liability management for a 10-year project financing involving 12 banks, including a deal-contingent interest-rate hedge that delivered US$10M+ in client savings.",
 "Designed FX and interest-rate hedging strategies for corporate and private equity clients across project finance, acquisition financing, refinancing and M&amp;A."]) + \
job("Delta National Bank", "New York, NY, Feb 2022 \u2013 Sep 2022", "Private Banking \u2013 Portfolio Manager", [
 "Managed a US$150M+ multi-asset portfolio for approximately 40 high-net-worth clients, monitoring performance and risk exposures."]) + \
job("MUFG Bank", "Sao Paulo, Brazil, Aug 2011 \u2013 Aug 2021", "Global Markets \u2013 Structuring and Sales", [
 "Structured cross-border loans and associated FX and interest-rate hedges for large Latin American corporates across multiple currencies, coordinating corporate banking, product specialists and international offices.",
 "Built derivatives pricing and risk tools and co-developed valuation and hedge-accounting methods with Risk; reviewed calculations monthly on behalf of the business.",
 "Originated hedges tied to acquisition financing, capital markets issuance and liability management, working directly with CFOs and treasurers.",
 "Led a corporate sales team of eight as annual Markets Products revenue grew from US$2M to US$40M+; owned business P&amp;L, budgeting and forecasting, with monthly variance reporting to senior management."]) + \
"""<div class="job"><p class="jobhead"><span class="co">HSBC Bank</span><span class="loc">Sao Paulo, Brazil, Jan 2005 \u2013 Aug 2011</span></p>
<p class="role">Corporate Treasury Sales \u2013 Global Markets (2007\u20132011)</p><ul>
<li>Designed and built a loan and FX pricing system adopted by more than 1,000 branches, standardizing FX and loan pricing across the branch network.</li>
<li>Executed FX, interest-rate, deposit, lending and trade finance business for 200+ corporate relationships, assessing exposures from client financial statements in partnership with Corporate Banking and Global Markets.</li></ul>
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
<p class="line"><b>FX products and execution:</b> FX spot, forwards, options, NDFs, swaps and cross-currency swaps; direct dealing execution and pricing; local and offshore market conventions and regulation</p>
<p class="line"><b>Cross-border payments and treasury:</b> Cross-border loans, payments and funding flows; corporate treasury and payment workflows; trade finance, deposits and lending; partnership with treasury, trade and securities services teams</p>
<p class="line"><b>Technology and data:</b> Excel, VBA, Python and SQL; pricing system design; valuation, reporting and workflow automation tools</p>
<p class="line"><b>Governance and documentation:</b> ISDA and CSA negotiation; client onboarding, trading limits and pre-trade controls; coordination with legal, compliance and risk partners</p>
<p class="line"><b>Languages:</b> Portuguese (native), English (fluent), Spanish (proficient)</p>

<h2>Awards</h2>
<p class="awards">ANZ Best Deal Award, March 2025 \u00b7 MUFG President\u2019s Award, June 2021 \u00b7 MUFG Excellence Award, May 2015</p>
<p class="iron">IRONMAN 70.3 Florianopolis 2019 and 2020, New York 2023, Boulder 2025 \u00b7 New York City Marathon 2022</p>
</body></html>"""

out = sys.argv[1]
HTML(string=html).write_pdf(out)
print("wrote", out)
