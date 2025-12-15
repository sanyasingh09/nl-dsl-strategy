import re

def parse_natural_language(text):
    text = text.lower()

    result = {
        "entry": [],
        "exit": []
    }

    if "buy when" in text or "enter when" in text:
    
        sma_match = re.search(r"(\d+)[-\s]?day moving average", text)
        if sma_match:
            period = int(sma_match.group(1))
            result["entry"].append({
                "left": "close",
                "operator": ">",
                "right": f"sma(close,{period})"
            })

        volume_match = re.search(r"volume.*above\s+(\d+\.?\d*)\s*(million|m)?", text)
        if volume_match:
            value = float(volume_match.group(1))
            if volume_match.group(2):
                value *= 1_000_000
            result["entry"].append({
                "left": "volume",
                "operator": ">",
                "right": int(value)
            })

    if "exit when" in text:
        rsi_match = re.search(r"rsi\s*\(?\s*(\d+)\s*\)?\s*below\s*(\d+)", text)
        if rsi_match:
            period = int(rsi_match.group(1))
            level = int(rsi_match.group(2))
            result["exit"].append({
                "left": f"rsi(close,{period})",
                "operator": "<",
                "right": level
            })

    return result
