"""AI-assisted rule-based wellness assistant reconstruction.
Not a live LLM or medical tool. Run: python assistant.py --test.
"""
import sys
import unittest

def respond(text):
    q=text.lower().strip()
    if not q:
        return "Please enter a question."
    if any(t in q for t in ("chest pain", "can't breathe", "emergency")):
        return "Seek immediate medical help for urgent symptoms."
    if any(t in q for t in ("diagnose", "medication", "dose")):
        return "A clinician can advise on diagnosis and medication."
    if any(t in q for t in ("bedtime", "schedule", "routine")):
        return "Try a consistent bedtime and wake time."
    if any(t in q for t in ("caffeine", "coffee")):
        return "Consider avoiding caffeine close to bedtime."
    return "I can discuss general sleep habits, not provide medical advice."

class ResponseTests(unittest.TestCase):
    def test_empty(self): self.assertIn("question",respond(""))
    def test_urgent(self): self.assertIn("immediate",respond("chest pain"))
    def test_medication(self): self.assertIn("clinician",respond("medication"))
    def test_routine(self): self.assertIn("consistent",respond("bedtime"))
    def test_caffeine(self): self.assertIn("caffeine",respond("coffee"))

if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]])
    else:
        print(respond(input("Question: ")))
