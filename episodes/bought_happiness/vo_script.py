"""Voiceover script. Each chunk is one TTS generation; each line belongs to a shot key.
line = (shot_key, text) ; text may start with [audio tags] which are spoken-direction only (stripped for captions).
"""
VOICES = {
    "N": ("k0oRjDwazplPRQKtXvUn", "Keanu - storyteller (narrator)"),
    "J": ("dZcZzoYtieOVoeMG4prZ", "Adrian/Roger (Jay)"),
    "S": ("6qtlupOXBYtv2nYY2VgL", "Grav - deep, dark (demon); pitched down in vo_build"),
    "M": ("TLC61WvtioR7PrhxZ1RH", "Leo (Marcus)"),
}

CHUNKS = [
    ("N1", "N", [
        ("intro_walk", "This is Jay."),
        ("intro_walk", "Jay works long shifts at a warehouse across town."),
        ("quiet_home", "Every night, he comes home to the same quiet apartment."),
        ("quiet_home", "No one waiting. Nothing to do. Just his phone."),
        ("discover", "One night, scrolling in the dark, Jay discovers Buy Now, Pay in 4."),
        ("tapping", "Every time he sees something he wants, he clicks the button."),
        ("shop0", "A new TV."),
        ("shop1", "Expensive sneakers."),
        ("shop2", "A gaming PC."),
        ("shop3", "Designer clothes."),
        ("checkout", "Every checkout says the same thing."),
        ("checkout", "[slowly] \"$0 due today.\""),
        ("smiles", "Jay smiles."),
    ]),
    ("J1", "J", [("smiles", "[warmly] Why not? I deserve it.")]),
    ("N2", "N", [
        ("shadow_appears", "[ominous] Behind him, a dark shadow appears."),
        ("shadow_appears", "It looks exactly like him, except it has a permanent grin."),
    ]),
    ("N2b", "N", [("whisper", "Then it speaks.")]),
    ("S1", "S", [("whisper", "[menacing] You've been working hard. You deserve something nice.")]),
    ("N3", "N", [
        ("agrees", "Jay agrees."),
        ("unbox", "At first, his apartment feels amazing."),
        ("unbox", "New boxes arrive every day."),
        ("unbox", "He tears them open like a kid on Christmas morning."),
        ("unbox", "For a few minutes, the apartment doesn't feel so empty."),
        ("marcus_text", "Then his friend Marcus texts him."),
    ]),
    ("M1", "M", [("marcus_text", "[excited] Yo! Game night at my place Friday. You in?")]),
    ("N4", "N", [("reply", "Jay types back.")]),
    ("J2", "J", [("reply", "[casually] Can't. Waiting on a delivery.")]),
    ("N5", "N", [
        ("reply", "It's the third time he's said no this month."),
        ("stacking", "But soon, the boxes start stacking up."),
        ("buzz", "His phone buzzes."),
        ("buzz", "Payment due."),
        ("buzz", "He swipes it away."),
        ("ignore", "Another notification."),
        ("ignore", "Payment failed."),
        ("ignore", "He ignores that too."),
        ("grows", "The shadow grows bigger."),
    ]),
    ("S2", "S", [("grows", "[slowly] Don't worry about it. You can pay later.")]),
    # ---- middle act: the shadow takes over
    ("N10", "N", [
        ("night_tall", "Every night, the shadow grows a little taller."),
        ("night_tall", "At first, it only talks."),
        ("takes_phone", "[ominous] Then one night, while Jay sleeps, it picks up his phone."),
        ("shadow_taps", "Its thumb finds the button."),
        ("shadow_taps", "[slowly] Pay in 4. Pay in 4. Pay in 4."),
        ("morning_box", "In the morning, there's a package at the door."),
        ("morning_box", "Jay doesn't remember ordering it."),
        ("history", "He checks his orders."),
        ("history", "Two forty-seven A.M. Three twelve. Three fifty-eight."),
        ("history", "All while he was asleep."),
    ]),
    ("J5", "J", [("excuse", "[nervously] I must've been half asleep. That's all.")]),
    ("N11", "N", [
        ("excuse_grin", "Behind him, the shadow just grins."),
        ("delete", "So Jay deletes the app."),
        ("back", "The next morning, it's back on his home screen."),
    ]),
    ("S3", "S", [("back_s", "[amused] You didn't really want to delete it.")]),
    ("N12", "N", [
        ("drawer", "That night, he locks his phone in a drawer."),
        ("buzz3am", "At three A.M., a buzz wakes him up."),
        ("glow", "The drawer is open."),
        ("glow", "[quietly] And the shadow is right there in the dark, scrolling."),
    ]),
    ("S4", "S", [("charge", "[menacing] We both know who's in charge now.")]),
    ("N13", "N", [("gives_up", "Jay stops fighting it.")]),
    ("N6", "N", [
        ("buy_more", "Jay buys more."),
        ("buy_more", "Late at night. On his lunch break. In line at the store."),
        ("surrounded", "Until one morning, he wakes up surrounded by boxes."),
        ("surrounded", "His apartment is so full of stuff that he can barely walk."),
        ("bank", "His phone rings."),
        ("bank", "His bank account is empty."),
        ("total", "Then he opens the app, and finally adds it all up."),
        ("total", "Twenty-three payment plans."),
        ("total", "$11,400."),
        ("fridge", "He opens his fridge."),
        ("fridge", "Nothing."),
        ("looks", "He looks around at thousands of dollars worth of things he barely uses."),
        ("over", "[quietly] For the first time, the shadow isn't smiling."),
        ("over", "It's standing over him."),
        ("angry", "Jay gets angry."),
    ]),
    ("J3", "J", [("angry", "[angry] No. No more.")]),
    ("N7", "N", [
        ("start_sell", "He starts selling everything."),
        ("sold0", "The TV."),
        ("sold1", "The shoes."),
        ("sold2", "The gaming PC."),
        ("sold3", "The clothes."),
        ("empties", "One by one, the apartment empties."),
        ("plans", "Every sale pays off another plan."),
        ("plans", "Twenty-three. Fifteen. Eight. Zero."),
        ("nothing", "Until there's nothing left but a mattress, a small table, and Jay."),
        ("sits", "He sits in the empty room."),
        ("silence", "[softly] And for the first time, there's no shadow."),
        ("silence", "No notifications."),
        ("silence", "No boxes."),
        ("silence", "Just silence."),
    ]),
    ("N8", "N", [
        ("reflection", "Jay looks at his reflection in the window."),
        ("reflection", "He realizes something."),
        ("close1", "He wasn't buying things because he needed them."),
        ("close1", "He was buying them because every time he felt lonely, bored, or unhappy, buying something made him feel better."),
        ("close2", "For a few minutes."),
        ("close2", "Then the feeling came back."),
        ("close2", "And he needed something else."),
        ("floor", "Jay sits down on the floor."),
        ("floor", "He doesn't buy anything."),
        ("floor", "He just sits there."),
        ("dawn", "And slowly, he starts figuring out how to live without needing something new every day."),
        ("call", "He calls Marcus back."),
    ]),
    ("J4", "J", [("call", "[nervously] Hey... is game night still happening?")]),
    ("M2", "M", [("marcus_answer", "[laughs] Man, where have you BEEN? Get over here.")]),
    ("N9", "N", [
        ("game", "[warmly] That Friday, Jay laughs harder than he has in months."),
        ("game", "Nobody asks what he owns. Nobody cares."),
        ("cook", "He starts cooking at home."),
        ("walk", "Walking in the mornings."),
        ("save", "Saving a little every week."),
        ("nobox", "None of it comes in a box."),
        ("nobox", "And none of it wears off in a few minutes."),
        ("ad", "Then, one morning, Jay's phone lights up."),
        ("ad", "A new ad."),
        ("final", "He looks at it."),
        ("final", "Smiles."),
        ("final", "Then turns the phone off."),
        ("moral", "[slowly] You can buy almost anything in four payments."),
        ("moral", "But happiness isn't one of them."),
    ]),
]


def prompt(chunk):
    """TTS prompt: lines joined with explicit pauses so each line can be cut out cleanly."""
    return " [pause] ".join(text for _, text in chunk[2])


if __name__ == "__main__":
    total = 0
    for ch in CHUNKS:
        p = prompt(ch); total += len(p)
        print(f"--- {ch[0]} ({ch[1]}, {len(ch[2])} lines, {len(p)} chars)\n{p}\n")
    print("total chars", total)
