"""Measure accuracy.  Usage: python eval.py notes.pdf questions.json"""
import json
import sys

import rag


def main(pdf_path, questions_path):
    chunks = rag.read_chunks(pdf_path)
    vectors = rag.build_index(chunks)
    with open(questions_path, encoding="utf-8") as f:
        tests = json.load(f)

    right_answer = right_page = with_page = 0
    for t in tests:
        result = rag.answer(t["question"], chunks, vectors)
        ok = t["expected"].lower() in result["answer"].lower()
        right_answer += ok
        if t.get("page"):
            with_page += 1
            right_page += any(s["page"] == t["page"] for s in result["sources"])
        print("PASS" if ok else "FAIL", "-", t["question"])

    print(f"\nAnswer accuracy: {right_answer}/{len(tests)}")
    print(f"Correct page retrieved: {right_page}/{with_page}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
