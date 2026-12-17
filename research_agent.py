# Business Research Agent
# Creates a cited brief on any company using collected sources

company = {
    "name": "Zerodha",
    "industry": "Stock Broking / Fintech",
    "founded": "2010",
    "headquarters": "Bengaluru, India",
    "founders": "Nithin Kamath and Nikhil Kamath"
}

sources = [
    {
        "title": "Zerodha - About Us",
        "url": "https://zerodha.com/about/",
        "fact": "Zerodha was founded in 2010 and is based in Bengaluru."
    },
    {
        "title": "Zerodha - Products",
        "url": "https://zerodha.com/products/",
        "fact": "Main products are Kite for trading, Coin for mutual funds, and Console for reports."
    },
    {
        "title": "Zerodha - Charges",
        "url": "https://zerodha.com/charges/",
        "fact": "Zerodha follows a discount broking model with low and flat charges."
    },
    {
        "title": "SEBI - Registered Stock Brokers",
        "url": "https://www.sebi.gov.in/",
        "fact": "Stock brokers in India are regulated by SEBI."
    }
]

def create_brief():
    lines = []
    lines.append(f"# Business Research Brief: {company['name']}")
    lines.append("")
    lines.append("## Company Overview")
    lines.append(f"- Industry: {company['industry']}")
    lines.append(f"- Founded: {company['founded']} [1]")
    lines.append(f"- Headquarters: {company['headquarters']} [1]")
    lines.append(f"- Founders: {company['founders']}")
    lines.append("")
    lines.append("## Products")
    lines.append("- Kite: Trading platform for stocks and F&O [2]")
    lines.append("- Coin: Direct mutual fund investment platform [2]")
    lines.append("- Console: Reports and portfolio dashboard [2]")
    lines.append("")
    lines.append("## Business Model")
    lines.append("- Discount broking with low, flat charges [3]")
    lines.append("- Revenue mainly from brokerage and account charges [3]")
    lines.append("- Fully online model, no physical branches for sales")
    lines.append("")
    lines.append("## Competitors")
    lines.append("- Groww")
    lines.append("- Upstox")
    lines.append("- Angel One")
    lines.append("- Dhan")
    lines.append("")
    lines.append("## Strengths")
    lines.append("- Low charges and simple pricing [3]")
    lines.append("- Strong technology platform, Kite [2]")
    lines.append("- Bootstrapped and profitable business")
    lines.append("- Trusted brand among Indian traders")
    lines.append("")
    lines.append("## Risks")
    lines.append("- SEBI regulation changes can affect revenue [4]")
    lines.append("- High competition from Groww and Upstox")
    lines.append("- Market crash can reduce trading volume")
    lines.append("")
    lines.append("## Sources")
    for index, source in enumerate(sources, start=1):
        lines.append(f"[{index}] {source['title']} - {source['url']}")
        lines.append(f"    Fact used: {source['fact']}")
    return "\n".join(lines)

brief = create_brief()
print(brief)

with open("company_brief.md", "w", encoding="utf-8") as file:
    file.write(brief)

print("\nBrief saved to company_brief.md")
