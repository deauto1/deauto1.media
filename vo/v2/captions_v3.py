#!/usr/bin/env python3
"""Captions + planned slots for the v3 games. Drafts only until a voiceover is added (RULES.md rule 18).
Run from the repo root: python3 vo/v2/captions_v3.py  (runs tools/caption_check.py on every caption and title)."""
import subprocess, sys, json
AR_END = "\n\nدي اوتو | ما نعلمك، إحنا نفهمك\n#دي_اوتو #DEAUTO #تحدي #سيارات"
EN_END = "\n\nDE AUTO | Cars, made simple\n#DEAUTO #cars #cartok #challenge"
P = [  # (clip, slot, tiktok title, caption)
 ('ar_fit',  '2026-11-30T12:00:00', '1% بس يركّبون الإطار في مكانه 🛞', '1% بس يقدرون 🛞\nاضغط مطوّل ووقّف الإطار في مكانه بالضبط…\nولو صدتها، صوّر الشاشة 👀\nكم محاولة احتجت؟ 👇' + AR_END),
 ('en_cafe', '2026-11-30T16:00:00', 'Are these lines tilted? 👀', 'Are these lines tilted? 👀\nLock in yes or no before the answer…\nthen send it to the friend who trusts his eyes 😏' + EN_END),
 ('ar_wall', '2026-11-30T18:15:00', 'توقّفها قبل الجدار بالضبط؟ 🧱', 'توقّفها قبل الجدار بدون ما تلمسه؟ 🧱\nاضغط مطوّل وهي أقرب ما تكون…\nولو صدتها، صوّر الشاشة 👀\nكم محاولة احتجت؟ 👇' + AR_END),
 ('en_nut',  '2026-11-30T21:00:00', 'Find the missing nut in 5 seconds 🔍', 'One wheel is missing a nut. You have 5 seconds 🔍\nComment your time 👇 and tag a friend to beat it' + EN_END),
 ('ar_wagon','2026-12-01T12:00:00', 'الإطار يلف بالعكس؟ 👀', 'الإطار يلف بالعكس… ولا عيونك تلعب عليك؟ 👀\nقل رأيك قبل ما يخلص المقطع 👇\nوأرسلها لصاحبك' + AR_END),
 ('en_cups', '2026-12-01T16:00:00', 'Where is the key? 🔑', 'Where is the key? A, B or C? 🔑\nComment before the reveal 👇\nthen tag someone who would lose it 😂' + EN_END),
 ('ar_cafe', '2026-12-01T18:15:00', 'الخطوط مايلة؟ 👀', 'الخطوط مايلة ولا مستقيمة؟ 👀\nقرّر قبل الجواب 👇\nوأرسلها لصاحبك اللي يقول عيونه ما تنخدع 😏' + AR_END),
 ('en_fit',  '2026-12-01T21:00:00', 'Put the wheel back on 🛞', 'Only 1% can put the wheel back on 🛞\nHold to pause… nail it and screenshot what you see 👀\nHow many tries? 👇' + EN_END),
 ('ar_nut',  '2026-12-02T12:00:00', 'لقيت المسمار الناقص قبل 5 ثواني؟ 🔍', 'إطار واحد ناقص مسمار… عندك 5 ثواني 🔍\nاكتب كم ثانية أخذت 👇 ومنشن صاحبك وتحدّاه' + AR_END),
 ('en_wall', '2026-12-02T16:00:00', 'Stop right before the wall 🧱', 'Can you stop right before the wall? 🧱\nPause as close as you can, no touching…\nnail it and screenshot what you see 👀' + EN_END),
 ('ar_cups', '2026-12-02T18:15:00', 'وين المفتاح؟ 🔑', 'وين المفتاح؟ A ولا B ولا C؟ 🔑\nلا ترمش… واكتب جوابك قبل ما ينكشف 👇\nومنشن اللي بيضيّعه 😂' + AR_END),
 ('en_wagon','2026-12-02T21:00:00', 'Is this wheel spinning backwards? 👀', 'Is this wheel spinning backwards? 👀\nSay yes or no before the end 👇\nthen send it to a friend' + EN_END),
]
if __name__ == '__main__':
    bad = 0
    for clip, slot, title, cap in P:
        for s in (title, cap):
            r = subprocess.run(['python3', 'tools/caption_check.py', s], capture_output=True, text=True)
            if r.returncode: bad += 1; print(clip, r.stdout, r.stderr)
        assert len(title) <= 90, clip
    print('captions', len(P), 'failures', bad)
    if '--json' in sys.argv: print(json.dumps(P, ensure_ascii=False))
    sys.exit(1 if bad else 0)
