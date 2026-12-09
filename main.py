"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Deterministic, standard library only, no network, no randomness.
"""

# The playbook text is a module constant, so the output is byte-identical on every run.
import os

PLAYBOOK = """72H, $0, 5 dentists x $100 = $500. Channel: Google Maps + email.

H0-4: On Google Maps search "dentist near [city]". Open 40 practices rated 3.5-4.4 stars with unanswered 1-star reviews. Note owner, email, unanswered 1-star count.
H4-8: With your AI assistant, draft 10 replies per practice: thank, apologise once, offer a fix, invite back. Build one HTML page per practice with its 10 replies + QR code to its Google review form.
H8-12: Email each owner this exact message: "Hi [name], I'm [you]. Your practice has [N] unanswered 1-star reviews on Google Maps, each one turns away new patients. I wrote 10 replies for your worst reviews, ready to paste. $100, pay only if you use them. Reply YES and I send them today, plus a QR card for happy patients. - [you]"
H12-36: Answer every YES within 1 hour. Send the page + QR card. Invoice $100 via Stripe payment link, due on delivery.
H36-72: Email unpaid YESes once: "Still want the replies? Link expires tonight." 5 paid = $500. Stop at 5."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
