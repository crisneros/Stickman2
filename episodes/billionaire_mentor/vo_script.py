"""WHAT IF ELON MUSK WAS YOUR MENTOR FOR 30 DAYS? (parody) -- voiceover script.
Each chunk is one TTS generation; each line belongs to a shot key.
line = (shot_key, text); [audio tags] are spoken direction only (stripped for captions).
"""
VOICES = {
    "N": ("k0oRjDwazplPRQKtXvUn", "Keanu/Zach - storyteller (narrator)"),
    "E": ("ZthjuvLPty3kTMaNKVKb", "Jackson - stock voice for the parody mentor (no imitation)"),
    "Y": ("dZcZzoYtieOVoeMG4prZ", "Adrian (you)"),
    "D": ("TLC61WvtioR7PrhxZ1RH", "Leo (Dre)"),
    "M": ("u0REnIJvUgcGQYW2Ux8K", "Ms. Harris (Mom)"),
}

CHUNKS = [
    ("N1", "N", [
        ("broke", "This is you."),
        ("bank", "You have eleven dollars and forty-three cents."),
        ("rent", "Your rent is due in thirty days."),
        ("noodles", "And dinner is a cup of noodles you've been saving since Tuesday."),
        ("knock", "Then, at three in the morning, someone knocks on your door."),
        ("reveal", "You open it. And standing there is Elon Musk."),
    ]),
    ("E1", "E", [("reveal", "[cheerfully] Hi. For the next thirty days, I'm your mentor.")]),
    ("Y1", "Y", [("prank", "[confused] Is this a prank?")]),
    ("E2", "E", [("prank", "[dryly] Pranks are inefficient.")]),
    ("N2", "N", [("contract", "He hands you a contract. One page. One rule.")]),
    ("E3", "E", [("contract", "Do everything I say. Quit, and you owe me one dollar.")]),
    ("N3", "N", [("sign", "You sign it. You don't even have a dollar.")]),
    # ---- day 1
    ("N4", "N", [
        ("d1_alarm", "Day one. Your alarm goes off at four A.M."),
        ("d1_kitchen", "Elon is already in your kitchen, eating your noodles."),
    ]),
    ("E4", "E", [("d1_kitchen", "[cheerfully] Morning. We have a lot to build.")]),
    ("N5", "N", [
        ("d1_safe", "He locks your phone in a tiny safe."),
        ("d1_bag", "Then he rolls out a sleeping bag under your desk."),
    ]),
    ("Y2", "Y", [("d1_bag", "[confused] What's that for?")]),
    ("E5", "E", [("d1_bag", "Tonight.")]),
    # ---- day 2
    ("N6", "N", [("d2_statement", "Day two. He reads your bank statement. Out loud.")]),
    ("E6", "E", [
        ("d2_statement", "Forty-seven dollars on tacos. Nineteen dollars on a game skin."),
        ("d2_hat", "Six dollars on... a digital hat?"),
    ]),
    ("Y3", "Y", [("d2_hat", "[defensive] It was on sale.")]),
    ("E7", "E", [("d2_list", "Let's use first principles. What do you actually need?")]),
    ("N7", "N", [("d2_list", "You make a list. It's very short.")]),
    # ---- day 5
    ("N8", "N", [
        ("d5_rocket", "Day five. He makes you build a model rocket in the parking lot."),
        ("d5_boom", "It explodes on the launch pad."),
    ]),
    ("Y4", "Y", [("d5_boom", "[panicking] I'm so sorry!")]),
    ("E8", "E", [("d5_sorry", "[excited] Why? Now we know what doesn't work. Build another one.")]),
    ("N9", "N", [("d5_again", "The second one flies. Kind of. Sideways.")]),
    # ---- day 7
    ("N10", "N", [("d7_twenty", "Day seven. Elon hands you a twenty-dollar bill.")]),
    ("E9", "E", [("d7_twenty", "Turn this into forty dollars by sunset.")]),
    ("N11", "N", [
        ("d7_lemon", "You buy lemons. You make lemonade. You set up a stand."),
        ("d7_rain", "Then it starts raining."),
        ("d7_rain", "Nobody wants lemonade in the rain."),
    ]),
    ("E10", "E", [
        ("d7_lesson", "If nothing's failing, you're not trying anything new."),
        ("d7_lesson", "Now. What do people need, right now?"),
    ]),
    # ---- day 9
    ("N12", "N", [
        ("d9_court", "Day nine. You notice something."),
        ("d9_court", "The basketball courts are packed. It's ninety degrees. And there's no water fountain."),
        ("d9_bottles", "You spend your last eleven dollars on a case of water."),
        ("d9_sell", "You sell every bottle for two dollars."),
        ("d9_sell", "Forty-eight dollars."),
        ("d9_proud", "The first money you've ever made without a boss."),
    ]),
    # ---- day 12
    ("N13", "N", [
        ("d12_tired", "Day twelve. You're exhausted. Everything hurts."),
        ("d12_quit", "At two in the morning, you decide to quit."),
        ("d12_elon", "But Elon is still awake at your kitchen table, working on a laptop."),
    ]),
    ("E11", "E", [
        ("d12_elon", "[calmly] You can quit. That's allowed."),
        ("d12_choice", "Or you can sleep, and we try again tomorrow."),
    ]),
    ("N14", "N", [("d12_sleep", "You sleep.")]),
    # ---- day 15
    ("N15", "N", [
        ("d15_wake", "Day fifteen. You wake up at three fifty-nine. Before the alarm."),
        ("d15_cart", "And your water business is selling a hundred bottles a day."),
    ]),
    # ---- day 18
    ("N16", "N", [("d18_call", "Day eighteen. Your friend Dre calls.")]),
    ("D1", "D", [("d18_call", "[excited] Bro! Party boat Saturday! Only two hundred dollars!")]),
    ("Y5", "Y", [("d18_no", "[calmly] Nah. I'm good.")]),
    ("D2", "D", [("d18_who", "[shocked] Who is this? What did you do with my friend?")]),
    # ---- day 21
    ("N17", "N", [
        ("d21_ban", "Day twenty-one. Disaster."),
        ("d21_ban", "The city bans sellers at the park."),
        ("d21_ban", "Your business is gone. Overnight."),
        ("d21_tell", "You tell Elon. He smiles."),
    ]),
    ("E12", "E", [("d21_tell", "Good.")]),
    ("Y6", "Y", [("d21_good", "[upset] Good?!")]),
    ("E13", "E", [
        ("d21_good", "Constraints make you creative."),
        ("d21_cooler", "Now find out if you're a business. Or just a guy with a cooler."),
    ]),
    # ---- day 23
    ("N18", "N", [
        ("d23_think", "Day twenty-three. So you think. Where else are people thirsty?"),
        ("d23_list", "Gyms. Construction sites. Car washes."),
        ("d23_gym", "You walk into every gym in town with a cooler and a smile."),
        ("d23_no", "Nine of them say no."),
        ("d23_yes", "The tenth says yes. Three hundred bottles a week."),
    ]),
    # ---- day 29
    ("N19", "N", [
        ("d29_count", "Day twenty-nine. You count your money."),
        ("d29_count", "Twelve hundred dollars. Rent is paid, with money left over."),
    ]),
    ("E14", "E", [("d29_test", "Tomorrow is your final test.")]),
    # ---- day 30
    ("N20", "N", [("d30_dollar", "Day thirty. Elon puts one dollar on the table.")]),
    ("E15", "E", [("d30_dollar", "Turn this dollar into ten thousand dollars. By midnight.")]),
    ("N21", "N", [
        ("d30_slide", "Thirty days ago, you would've panicked."),
        ("d30_slide", "Now, you slide the dollar back."),
    ]),
    ("Y7", "Y", [("d30_keep", "[calmly] Keep it. I don't need fast money. I'm building something that lasts.")]),
    ("N22", "N", [("d30_grin", "Elon grins.")]),
    ("E16", "E", [
        ("d30_grin", "[warmly] That's the right answer."),
        ("d30_job", "Honestly? I came here to recruit you. Want a job?"),
    ]),
    ("Y8", "Y", [("d30_no", "[confidently] Thanks. But I've got a business to run.")]),
    ("E17", "E", [("d30_no", "[laughs] Even better.")]),
    ("N23", "N", [
        ("d30_rocket", "He walks outside, climbs into a rocket in your parking lot, and he's gone."),
        ("mom_call", "Your phone buzzes. It's Mom."),
    ]),
    ("M1", "M", [("mom_call", "[confused] Baby, why is there a rocket in your parking lot?")]),
    ("Y9", "Y", [("mom_answer", "[laughing] Long story, Mom. But I can pay my rent.")]),
    ("N24", "N", [
        ("ending", "Thirty days ago, you had eleven dollars."),
        ("ending", "Now you have a business. A savings account."),
        ("ending_scorch", "And a giant scorch mark in the parking lot."),
    ]),
]


def prompt(chunk):
    """TTS prompt: lines joined with explicit pauses so each line can be cut out cleanly."""
    return " [pause] ".join(text for _, text in chunk[2])


if __name__ == "__main__":
    total = 0
    for ch in CHUNKS:
        p = prompt(ch); total += len(p)
        print(f"{ch[0]}|{ch[1]}|{p}")
    print("total chars", total, "chunks", len(CHUNKS))
