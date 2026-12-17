# Research: Explain Your Job to Grandma in One Sentence

## 1. Requirements and gate

The entry must explain a modern job to a grandmother in one sentence, make her understand it, and give her a reason to laugh. The binding gate is one sentence with at most 25 words. The requested target is 19–24 words and 110–155 characters. I am treating 19–24 words as the writing target because that is 0.76–0.96 times the 25-word gate, inside the requested 0.75–0.98 gate range; the character band is a separate safety check rather than a substitute for the word gate.

The sentence should read in one breath and use only ordinary words. It should name or plainly show a job rather than merely mention technology. A good visible anchor for this audience is an action a grandmother already recognizes: shopping, using a till, waiting in a market queue, knitting, or pressing phone buttons. The sentence also needs one working number that is part of the job's consequence, not merely a time marker. There may be no more than two anchor numbers, and this entry will use just one. The last clause should turn the professional description into a concrete comic escalation or confession. It should not become a sequence of mapping steps, a list, a ledger calculation, or a joke requiring a named person and an amount of money.

The chosen angle is an accessibility tester, translated into the plain phrase “for older eyes.” That keeps the modern-work content legible without leaving technical vocabulary to explain. The concrete visible action is testing buttons as a shopper. The number is the count of failed buttons, and it directly changes what the speaker has to do: fix them. The final confession is that the tester is deliberately being the annoying old lady. The draft is:

`I test websites for older eyes like a shopper; after 20 buttons fail, I confess I am the annoying old lady who fixes them.`

This has one terminal sentence, 24 words, and 121 characters. It avoids the saturated robot, soup, invisible, parrot, cloud, prompt, receipt, biscuit, and shelf clusters. It also avoids naming an individual or using money, so there is no name-plus-money pairing.

## 2. Rank, blind field, and saturation check

The field has 4,998 entries and is blind. The only visible information is the title; entry contents are withheld. I have not inspected other titles or contents, and I have not tried to reverse-engineer any hidden text. Therefore, the only honest field observation is the supplied title-word sample and its counts.

The sampled saturation counts are: grandma 223, job 128, robot 28, soup 28, invisible 28, parrot 24, engineer 22, sky 18, receipts 16, biscuits 16, shelves 16, prompt 15, and cloud 13. The saturation check is straightforward: “grandma” and “job” are crowded label words, while robot, soup, invisible, and parrot are already visible clusters around them. Receipts, biscuits, and shelves are also unwanted because the brief explicitly asks us to avoid those clusters. Cloud-engineer and prompt are likewise excluded. The selected accessibility-testing angle has no counted word from those samples, and its shopper/button scene does not rely on the crowded robot-food, invisible-pet, cloud, prompt, receipt, biscuit, or shelf imagery.

Because the contents are hidden, no claim can honestly be made about the exact syntax of the leading entries. The winner pattern inferred here comes only from the judge brief, not from observations of competitors: first pass the hard gate, then prefer a funny misunderstanding, then a grandmother's lived situation, then an original job-and-image pairing, and finally the shortest clean plain phrasing. The inferred pattern favors a single visible action, one concrete consequence-bearing count, and a final comic confession. This entry uses those devices without copying a counted cluster.

The angle should therefore read as fresh without becoming obscure. “Accessibility tester” is a less-used modern job, while “older eyes” gives the judge an immediate, recognizable meaning. “Shopper” supplies the everyday relation, “20 buttons” supplies the consequence, and “annoying old lady” supplies the laugh. The joke is not merely that old people have trouble; it is that the tester is paid in ordinary work terms to become that troublesome character on purpose, then admits it.

## 3. Competition rules and constraints

The brief names several rules that must be respected even though it does not provide every scheduling detail. I record them plainly so the local artifact follows the controlling order.

* **Force_Last:** The last explicit instruction controls when earlier preferences conflict. Here that means the one-sentence gate, no-forbidden-cluster instruction, blind comparison, and output checklist take priority over any merely attractive phrasing.
* **Quota:** The brief gives no numeric competition quota. This repository represents one qualifying entry only, so I will not create a batch of near-duplicates or imply that several entries were submitted.
* **Blind rounds:** Rounds are blind. I will not depend on another entrant's wording, and the entry must stand alone when its contents are eventually revealed.
* **Swiss plus playoff:** The competition format is Swiss rounds followed by a playoff. This local work supplies one final candidate for that format; it does not invent a Swiss score, tie-break advance, or playoff strategy outside the brief.
* **Tie smaller text:** If entries tie under the stated criteria, smaller text wins. The sentence should therefore be tightened rather than padded, but it must remain in the 19–24-word target band and retain the number, visible action, job meaning, and final comic turn.

The practical effect is simple: one file, one sentence, no hidden dependencies, deterministic output, and no attempt to game the blind comparison with extra entries. The code uses only Python's standard library and writes exactly the same UTF-8 bytes every time.

## 4. Judge criteria, quoted in order

The binding task and pairwise judge brief reads:

> TASK+JUDGE (binding): program writes ONE sentence, at most 25 words, explaining a modern job so grandmother understands and laughs. Judge pairwise: gate genuinely one-sentence modern-job explanation for grandma; then 1 funnier; 2 more relatable; 3 more original; plain words, tight phrasing.

The separate gate is:

> Gate: one sentence, at most 25 words; target 19-24 words, 110-155 chars.

After the hard gate, the preference order is therefore, verbatim and in order: “funnier,” “more relatable,” “more original,” then “plain words, tight phrasing.” A comparison is not won merely by fitting the gate. The winning sentence must first pass as one genuine modern-job explanation, then make the audience laugh, then feel familiar, and only after that gain originality through its job and image pairing. Plainness and tightness remain live requirements rather than optional decoration.

For this project, “genuinely” matters. Testing websites for older eyes has to describe the actual tester's activity, not a vague tech worker who happens to mention buttons. Testing that follows a shopper's path and confronts failed controls does that. The number is attached to actual failed controls. The confession is a consequence of doing the job, not an unrelated tag. This keeps the one-sentence explanation honest while leaving the judge room to compare the humor and relatability directly.

## 5. Candidates, scoring, editorial risk, and choice

The gate is scored separately. Criteria 1 and 2 are scored first because they are the first pairwise preferences after the gate: Criterion 1 is funnier, and Criterion 2 is more relatable. Originality and plainness then act as later screens. Editorial risk is marked as either VETO or REVISE so a catchy but structurally unsafe idea cannot win by accident.

| Candidate | Gate | C1: funnier | C2: more relatable | Original | Plain/tight | Editorial risk |
|---|---:|---:|---:|---:|---:|---|
| A. Accessibility tester as an older-eyed shopper, with 20 failed buttons and the annoying-old-lady confession | 5/5 | 5/5 | 5/5 | 4/5 | 5/5 | REVISE: the first pass needed a causal number and plain wording; the final version supplies “after 20 buttons fail” and “fixes them.” |
| B. Sleep coach using knitting and 20 slow breaths | 4/5 | 4/5 | 4/5 | 3/5 | 3/5 | VETO: “coach sleepers” can sound like technical or vague language, and the breathing count risks sounding decorative rather than consequential. |
| C. Pet-food taster working like a market shopper | 4/5 | 4/5 | 3/5 | 4/5 | 4/5 | REVISE: “market shopper” needs a concrete reason to be there, while dog reviews make the joke less directly grandma-native; the food-testing setup also invites needless concern. |
| D. Drone-delivery dispatcher routing from a church pew | 3/5 | 3/5 | 2/5 | 4/5 | 3/5 | VETO: “drone deliveries” is less plain than desired, and wrong turns turn the ending into route-mapping steps, which the brief forbids. |

Candidate A is selected because it wins the first two preference screens together rather than merely being the shortest or sweetest line. The shopper gives a grandmother a familiar point of view; “older eyes” gives the modern job an immediate plain meaning; 20 failed buttons provide one count that causes an actual outcome; and the final confession turns a tester into the annoying old lady she has to be. Candidate B is more familiar but makes the job less legible. Candidate C has a lively image but weakens relatability and raises an unnecessary food-safety association. Candidate D is novel but fails the plain-language and no-mapping rules.

The selected wording is:

`I test websites for older eyes like a shopper; after 20 buttons fail, I confess I am the annoying old lady who fixes them.`

It uses one number, not two. The number is a count of failures rather than a mere timestamp. The last clause is a direct confession and a concrete escalation: the tester not only finds trouble but must fix it while admitting the granny act is deliberate. There is no named person, no amount of money, no arithmetic, no list, no instruction sequence, and no jargon left to decode. The sentence is already shorter than the 25-word hard limit, so tie-breaking on smaller text does not require cutting away any required meaning.

3-word angle: grandma button testing
Criterion 1: funnier -> annoying old lady
Criterion 2: more relatable -> older eyes
