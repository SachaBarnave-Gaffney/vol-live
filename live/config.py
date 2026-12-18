from volfc.models import GJR, HAR, BoostingAll, HARExtra

MARKETS = {"S&P 500": "^GSPC", "NASDAQ Composite": "^IXIC"}
LEVELS = (0.01, 0.05)
BENCHMARK = HAR.name


def live_models():
    return [HAR(), HARExtra(), GJR(), BoostingAll()]