SCANNER_PATTERNS = {
    "zgrab": "ZGrab",
    "masscan": "Masscan",
    "nuclei": "Nuclei",
    "nmap": "Nmap",
    "shodan": "Shodan",
    "gobuster": "Gobuster",
    "nikto": "Nikto",
    "postmanruntime": "Postman",
    "curl": "curl",
    "python-requests": "Python Requests",
    "go-http-client": "Go HTTP Client",
}


def classify_scanner(user_agent: str | None) -> str:
    if not user_agent:
        return "Unknown"
    ua_lower = user_agent.lower()
    for pattern, name in SCANNER_PATTERNS.items():
        if pattern in ua_lower:
            return name
    return "Other"


# country name -> ISO 3166-1 alpha-2, for frontend flag icons
COUNTRY_NAME_TO_CODE = {
    "United States": "US",
    "Netherlands": "NL",
    "France": "FR",
    "Germany": "DE",
    "United Kingdom": "GB",
    "Sweden": "SE",
    "Singapore": "SG",
    "Switzerland": "CH",
    "Russia": "RU",
    "Hong Kong": "HK",
    "Bulgaria": "BG",
    "Hungary": "HU",
    "Italy": "IT",
    "Poland": "PL",
    "South Korea": "KR",
    "Brazil": "BR",
    "Iran": "IR",
    "Turkey": "TR",
    "India": "IN",
    "Japan": "JP",
    "South Africa": "ZA",
    "Pakistan": "PK",
    "Canada": "CA",
    "Andorra": "AD",
    "Thailand": "TH",
    "United Arab Emirates": "AE",
    "Mexico": "MX",
    "Malaysia": "MY",
    "Finland": "FI",
    "Australia": "AU",
    "Taiwan": "TW",
    "Lithuania": "LT",
    "Philippines": "PH",
    "Argentina": "AR",
    "Indonesia": "ID",
    "Vietnam": "VN",
    "Belgium": "BE",
    "Luxembourg": "LU",
    "Romania": "RO",
    "Seychelles": "SC",
    "Nigeria": "NG",
    "Mongolia": "MN",
    "Ireland": "IE",
    "Norway": "NO",
    "Czechia": "CZ",
    "Ecuador": "EC",
    "Spain": "ES",
    "Ukraine": "UA",
    "Albania": "AL",
    "Colombia": "CO",
    "Kenya": "KE",
    "Macao": "MO",
    "Tunisia": "TN",
    "Kuwait": "KW",
    "Armenia": "AM",
    "Greece": "GR",
    "Austria": "AT",
    "Uruguay": "UY",
    "Cambodia": "KH",
    "Guatemala": "GT",
    "Denmark": "DK",
    "Bosnia and Herzegovina": "BA",
    "Israel": "IL",
    "Estonia": "EE",
}


def country_code_for(country_name: str | None) -> str:
    if not country_name:
        return "XX"
    return COUNTRY_NAME_TO_CODE.get(country_name, "XX")
