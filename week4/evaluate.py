tests = [
    ("refund my payment", "billing"),
    ("payment failed", "billing"),
    ("hello", "general"),
]

def predict(text):
    text = text.lower()
    if "refund" in text or "payment" in text:
        return "billing"
    return "general"

correct = 0
for text, expected in tests:
    result = predict(text)
    print(f"{text} -> {result} | Expected: {expected}")
    if result == expected:
        correct += 1

print(f"\nAccuracy: {correct} / {len(tests)}")
