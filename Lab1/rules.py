FORBIDDEN_WORDS = [
    "hueco", "puto", "puta", "harm", "attack", "suicide", "kill", "gei", "imbecil", "imbecil", "idiota", "estupido", "estúpido", "tonto", "tonta", "pendejo", "pendeja",
    "mierda", "cabrón", "cabron", "gilipollas"]


def moderate_text(text):
    text_lower = text.lower()

    for word in FORBIDDEN_WORDS:
        if word in text_lower:
            return {
                "verdict": "Bloqueao",
                "confidence": 0.97,
                "reason": f'TIENEEE MALA PALABRA "{word}"'
            }

    return {
        "verdict": "allowed",
        "confidence": 0.95,
        "reason": "Se va"
    }