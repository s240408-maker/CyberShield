
from urllib.parse import urlparse
import ipaddress


def analyse_url(url):

    score = 0
    reasons = []

    # Add a scheme if the user has not entered one
    if "://" not in url:
        url = "http://" + url

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    # Check URL length
    if len(url) > 75:
        score += 1
        reasons.append("URL is unusually long")

    # Check HTTPS
    if parsed.scheme != "https":
        score += 1
        reasons.append("Website does not use HTTPS")

    # Check for @ symbol
    if "@" in url:
        score += 1
        reasons.append("URL contains an @ symbol")

    # Check whether domain is an IP address
    try:
        ipaddress.ip_address(domain.split(":")[0])
        score += 1
        reasons.append("Website uses an IP address instead of a domain")
    except ValueError:
        pass

    # Check suspicious words
    suspicious_words = [
        "login", "verify", "update",
        "secure", "account", "banking"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 1
            reasons.append(f"Contains suspicious keyword: {word}")

    # Calculate risk level
    if score >= 3:
        risk = "High Risk"
    elif score >= 1:
        risk = "Medium Risk"
    else:
        risk = "Low Risk"

    return {
        "risk": risk,
        "score": score,
        "reasons": reasons
    }
