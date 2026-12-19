import random

LINES = [
    "Quick question (sorry to bother you during your one quiet hour)",
    "We can cut your costs by 40%. Or your inbox by 100%.",
    "I noticed your inbox is empty. Want one more email?",
    "This email is personalized. By a robot. A nice robot.",
    "You probably get 50 of these. Mine is shorter. Barely.",
    "One question: are you busy? Yes. Bye.",
    "We help teams like yours. Yours is better than most.",
    "This is not spam. It's a digital handshake.",
    "I'll keep this short. You'll keep it in trash.",
    "Re: re: re: your inbox (we should talk)",
]

if __name__ == "__main__":
    print(random.choice(LINES))
