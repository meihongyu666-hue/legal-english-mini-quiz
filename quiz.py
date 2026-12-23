"""Practice ten English–Chinese vocabulary pairs. Python 3.8+, offline."""
import argparse
import random

WORDS = {
    "action": "民事诉讼", "right of action": "诉权",
    "duty": "法律义务", "liability": "法律责任",
    "agent": "代理人", "judgment": "判决与裁判",
    "agreement": "协议与约定", "rule of law": "法治原则",
    "acquiescence": "默示同意", "contempt of court": "藐视法庭",
}


def questions(reverse=False):
    pairs = list(WORDS.items())
    random.shuffle(pairs)
    for term, meaning in pairs:
        prompt, answer = (meaning, term) if reverse else (term, meaning)
        pool = list(WORDS if reverse else WORDS.values())
        pool.remove(answer)
        options = random.sample(pool, 3) + [answer]
        random.shuffle(options)
        yield prompt, options, answer, term


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reverse", action="store_true", help="Chinese to English")
    missed = []
    for i, (prompt, options, answer, term) in enumerate(
            questions(parser.parse_args().reverse), 1):
        print(f"\n{i}/{len(WORDS)}  {prompt}")
        for j, option in enumerate(options, 1):
            print(f"  {j}. {option}")
        choice = input("1-4 > ").strip()
        while choice not in ("1", "2", "3", "4"):
            choice = input("1-4 > ").strip()
        if options[int(choice) - 1] == answer:
            print("✓")
        else:
            print("✗", answer)
            missed.append(term)
    print(f"\nScore 得分 {len(WORDS) - len(missed)}/{len(WORDS)}")
    for term in missed:
        slug = term.replace(" ", "-")
        print(term, WORDS[term], f"https://fayanshibei.cn/terms/{slug}/")


if __name__ == "__main__":
    main()
