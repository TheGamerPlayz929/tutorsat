from .base import build_choices

WIC_FRAMES = {
    "easy": [
        {"text": "Because the trail had dried out overnight, the hikers set off at a "
                 "______ pace.",
         "answer": "brisk",
         "distractors": ["sluggish", "wary", "treacherous"],
         "explanation": "A dried trail removes the obstacle that would force a slow or "
                        "careful pace, so 'brisk' fits the causal cue 'because'."},
        {"text": "The recipe is ______: it lists only five ingredients and takes ten "
                 "minutes.",
         "answer": "simple",
         "distractors": ["elaborate", "costly", "secretive"],
         "explanation": "Few ingredients and little time support 'simple'; the colon "
                        "signals the clause explains the blank."},
        {"text": "After the storm knocked out the power, the town issued a ______ "
                 "asking residents to conserve water.",
         "answer": "notice",
         "distractors": ["penalty", "forecast", "recipe"],
         "explanation": "An official request to conserve water is a notice; the other "
                        "nouns do not fit 'issued a ___ asking residents to...'."},
        {"text": "To keep the soup from sticking to the pot, stir it ______.",
         "answer": "occasionally",
         "distractors": ["permanently", "reluctantly", "formally"],
         "explanation": "Preventing sticking requires periodic stirring; the purpose "
                        "clause rules out the other adverbs."},
        {"text": "The garden path was completely ______ after weeks of rain, so "
                 "visitors were told to wear boots.",
         "answer": "muddy",
         "distractors": ["swept", "paved", "arid"],
         "explanation": "Weeks of rain produce mud, and boots suit a muddy path; "
                        "'so' links the weather to the condition."},
        {"text": "Because the ferry runs only twice a day, missing it means a long "
                 "______.",
         "answer": "delay",
         "distractors": ["voyage", "discount", "reservation"],
         "explanation": "Missing the boat forces waiting until the next sailing: a "
                        "delay. The causal 'because' points at the consequence."},
        {"text": "The lecture was so ______ that several students quietly slipped "
                 "out halfway through.",
         "answer": "tedious",
         "distractors": ["riveting", "brief", "optional"],
         "explanation": "Slipping out signals boredom; 'so ... that' makes the blank "
                        "the cause of the exits."},
        {"text": "To shield the seedlings from frost, the farmer spread an ______ "
                 "layer of straw over the beds.",
         "answer": "insulating",
         "distractors": ["ornamental", "edible", "optional"],
         "explanation": "Protecting from frost requires insulation; the purpose "
                        "phrase 'to shield' selects it."},
    ],
    "medium": [
        {"text": "Critics dismissed the novel as sentimental, yet its ______ portrayal "
                 "of grief moved many readers to tears.",
         "answer": "unsparing",
         "distractors": ["tender", "nostalgic", "idealized"],
         "explanation": "'Yet' signals contrast with 'sentimental'; an unsparing "
                        "(unflinching) portrayal contrasts with sentimental treatment."},
        {"text": "The committee's report was deliberately ______, avoiding technical "
                 "terms so that any resident could understand it.",
         "answer": "accessible",
         "distractors": ["exclusive", "terse", "confidential"],
         "explanation": "Avoiding jargon so anyone can understand defines accessible "
                        "writing; 'terse' concerns brevity, not clarity."},
        {"text": "Rather than ______ the problem, the mayor confronted it directly in "
                 "her opening remarks.",
         "answer": "evading",
         "distractors": ["celebrating", "documenting", "exaggerating"],
         "explanation": "'Rather than' sets up a contrast with confronting directly, "
                        "which is the opposite of evading."},
        {"text": "Although the early data seemed to ______ the team's hypothesis, "
                 "further trials revealed a measurement error, and support for the "
                 "hypothesis returned.",
         "answer": "undermine",
         "distractors": ["confirm", "require", "summarize"],
         "explanation": "Support 'returned' after the error was found, so the flawed "
                        "data must have appeared to weaken ('undermine') the hypothesis."},
        {"text": "The manuscript was remarkable not for what it included but for what "
                 "it quietly ______: any mention of the dispute was absent.",
         "answer": "omitted",
         "distractors": ["celebrated", "summarized", "predicted"],
         "explanation": "'Absent' and the contrast with 'included' require omitting; "
                        "the colon introduces the evidence for the blank."},
        {"text": "Her reading of the contract rests on a ______ chain of inference, "
                 "each link weaker than the one before it.",
         "answer": "fragile",
         "distractors": ["rigorous", "direct", "published"],
         "explanation": "'Each link weaker' describes a fragile chain; the appositive "
                        "phrase defines the blank."},
        {"text": "The old bridge was closed to cars but stayed open to foot traffic, "
                 "a compromise that ______ both preservation and practical needs.",
         "answer": "balanced",
         "distractors": ["abandoned", "ignored", "complicated"],
         "explanation": "A partial closure serving two kinds of needs is best "
                        "described as balancing them."},
        {"text": "Long treated as a mere stopover, the port town has since been "
                 "______ among the region's essential destinations.",
         "answer": "ranked",
         "distractors": ["lost", "charged", "refunded"],
         "explanation": "'Among the essential destinations' calls for ranked; the "
                        "contrast with 'mere stopover' marks the change in standing."},
    ],
    "hard": [
        {"text": "Far from being ______, the settlement's earliest laws reveal a "
                 "striking attention to individual property rights.",
         "answer": "haphazard",
         "distractors": ["orderly", "authoritarian", "obsolete"],
         "explanation": "'Far from being X, ... reveal striking attention to order' "
                        "requires X to mean lacking order: haphazard."},
        {"text": "The pianist's interpretation was anything but reverent: her ______ "
                 "tempo changes startled an audience expecting deference to the score.",
         "answer": "audacious",
         "distractors": ["meticulous", "measured", "orthodox"],
         "explanation": "Anything but reverent, startling those expecting deference, "
                        "calls for audacious (bold) tempo changes."},
        {"text": "Biologists once assumed the species bred only in spring, but recent "
                 "fieldwork suggests its breeding schedule is more ______ than "
                 "previously thought.",
         "answer": "flexible",
         "distractors": ["seasonal", "predictable", "ritualized"],
         "explanation": "Evidence against a fixed spring pattern implies the schedule "
                        "is more flexible than assumed."},
        {"text": "The archivist's catalog was so ______ that even veteran researchers "
                 "needed a guide to navigate it.",
         "answer": "convoluted",
         "distractors": ["intuitive", "concise", "annotated"],
         "explanation": "Needing a guide to navigate signals excessive complexity: "
                        "convoluted. The 'so...that' structure links cause and effect."},
        {"text": "The biography resists the genre's usual arc: rather than tracing a "
                 "steady rise, it charts a career punctuated by ______ reversals.",
         "answer": "abrupt",
         "distractors": ["inevitable", "gradual", "deserved"],
         "explanation": "'Rather than a steady rise' requires reversals that break "
                        "steadiness: abrupt ones."},
        {"text": "Far from ______ the controversy, the committee's cautious wording "
                 "only sharpened it.",
         "answer": "defusing",
         "distractors": ["igniting", "studying", "recording"],
         "explanation": "'Only sharpened' contrasts with the blank via 'far from': "
                        "the wording failed to defuse the dispute."},
        {"text": "What the novel loses in plot it recovers in texture: its ______ "
                 "attention to ordinary labor elevates scenes of housework and harvest.",
         "answer": "minute",
         "distractors": ["casual", "hasty", "fictional"],
         "explanation": "'Recovers in texture' implies fine-grained closeness; minute "
                        "(pronounced my-NEWT) means extremely detailed."},
        {"text": "The archive's value lies less in individual documents than in their "
                 "______: read together, the letters map a decade of quiet dissent.",
         "answer": "accumulation",
         "distractors": ["destruction", "isolation", "appraisal"],
         "explanation": "'Read together' and 'less than individual' point to the "
                        "power of accumulation; isolation states the opposite."},
    ],
}

PURPOSE_PASSAGES = [
    {"tier": "easy",
     "passage": ("Some researchers argue that walking meetings improve workplace "
                 "creativity. In one study, employees who walked during group "
                 "meetings produced about twice as many novel ideas as seated groups "
                 "did. Critics note that energetic employees may simply choose to "
                 "walk more. Even so, several companies now schedule short walks "
                 "before brainstorming sessions."),
     "correct": ("Present a claim about walking meetings and cite supporting "
                 "evidence while acknowledging a limitation"),
     "distractors": ["Narrate the history of one company's meetings chronologically",
                     "Argue that research on workplace creativity should be abandoned",
                     "Compare two competing models of office furniture"]},
    {"tier": "easy",
     "passage": ("The town of Bell Harbor paints its fire hydrants in bright designs "
                 "chosen by local artists. The project began when a retired painter "
                 "suggested it to the city council. Each design must still meet "
                 "visibility rules set by the fire department, and hydrants are "
                 "repainted whenever the paint fades below those standards."),
     "correct": ("Describe a public art project and explain how it balances "
                 "creativity with safety requirements"),
     "distractors": ["Persuade readers that all hydrants should be painted by artists",
                     "Explain why fire departments oppose public art projects",
                     "Recount a single artist's career from beginning to end"]},
    {"tier": "medium",
     "passage": ("For decades, the Meadowbrook covered bridge carried farm trucks "
                 "across the Otter River. When a new concrete span opened nearby, the "
                 "old bridge was scheduled for demolition. Residents formed a "
                 "preservation society and raised money to restore the structure as a "
                 "pedestrian walkway. The bridge now anchors an annual river festival "
                 "that draws visitors from across the county."),
     "correct": ("Trace how a threatened structure gained a new civic role through "
                 "community action"),
     "distractors": ["Argue that covered bridges are safer than concrete spans",
                     "Describe the engineering methods used to restore the bridge",
                     "Criticize county officials for wasting money on festivals"]},
    {"tier": "medium",
     "passage": ("Sociologist Dana Whitfield spent two years observing a community "
                 "kitchen where volunteers prepare meals from surplus grocery-store "
                 "produce. She found that most volunteers return not because of the "
                 "meals themselves but because the kitchen gives them a regular place "
                 "to know their neighbors. Whitfield argues that such kitchens work "
                 "best when organizers protect time for conversation instead of "
                 "maximizing efficiency."),
     "correct": ("Summarize research findings about why volunteers value community "
                 "kitchens"),
     "distractors": ["Recruit new volunteers for a community kitchen program",
                     "Prove that surplus produce could eliminate hunger entirely",
                     "Compare Whitfield's career with those of earlier sociologists"]},
    {"tier": "hard",
     "passage": ("Early critics dismissed the paintings of Alma Reyes because she had "
                 "no formal training; her canvases used house paint and salvaged wood "
                 "for frames. Yet the very directness that troubled those critics "
                 "became central to her reputation: later scholars argued that "
                 "Reyes's materials recorded, with unusual honesty, the economic "
                 "limits of the neighborhood she depicted."),
     "correct": ("Explain how qualities that once drew criticism came to define an "
                 "artist's standing"),
     "distractors": ["Claim that formal training is unnecessary for artistic success",
                     "Catalog every material Reyes used across her career",
                     "Contrast Reyes's neighborhood with wealthier districts at length"]},
    {"tier": "easy",
     "passage": ("The county's seed library lends heirloom seeds the way branches "
                 "lend books. Borrowers return nothing in spring; instead they save "
                 "seeds from whatever grew best and bring those back in autumn. The "
                 "exchange keeps local plant strains adapting to local soil."),
     "correct": ("Explain how a seed library operates and why its design suits its "
                 "purpose"),
     "distractors": ["Persuade farmers to abandon commercial seed companies",
                     "Rank several competing seed-lending programs by size",
                     "Follow one gardener through a single season day by day"]},
    {"tier": "medium",
     "passage": ("When the state capped annual rent increases, landlords warned that "
                 "building maintenance would suffer. Economists tracking the policy "
                 "found instead that repair requests rose slightly, though they note "
                 "that some owners shifted units toward short-term rentals, "
                 "shrinking the long-term housing supply."),
     "correct": ("Report early evidence that complicates both sides' predictions "
                 "about a rent cap"),
     "distractors": ["Argue that the rent cap should be repealed immediately",
                     "Explain how economists measure repair requests",
                     "Contrast rent policies across several different states"]},
    {"tier": "hard",
     "passage": ("Linguists documenting Alarne, a language spoken fluently by fewer "
                 "than two hundred people, expected its grammar to simplify as usage "
                 "faded. Instead, younger speakers have invented honorific forms no "
                 "elder uses. The finding unsettles a tidy assumption: contraction "
                 "does not always mean simplification."),
     "correct": ("Present research findings that overturn an expectation about how "
                 "languages change"),
     "distractors": ["Advocate for teaching Alarne in regional schools",
                     "Define honorific speech for a general audience",
                     "Recount the linguists' fieldwork trip chronologically"]},
    {"tier": "hard",
     "passage": ("The museum's conservators chose visible repair for the shattered "
                 "vase, filling its cracks with gold-toned lacquer rather than "
                 "disguising them. The choice reads as argument as much as "
                 "technique: the display proposes that damage, honestly marked, "
                 "belongs to an object's history."),
     "correct": ("Interpret a conservation choice as making a claim about damage "
                 "and history"),
     "distractors": ["Describe the chemical properties of gold-toned lacquer",
                     "Chronicle the vase's owners from creation to display",
                     "Criticize museums for failing to restore objects invisibly"]},
]

CTC_ENTRIES = [
    {"tier": "easy",
     "text1": ("Adding protected bike lanes downtown will reduce traffic injuries. "
               "City planners point to data from other municipalities showing "
               "consistent declines in cyclist-involved crashes."),
     "stances": {
         "supports": ("Cities that installed protected lanes saw injury rates fall "
                      "within two years. A five-year study of twenty cities "
                      "confirmed the trend held across different street layouts."),
         "contradicts": ("Injury rates on our city's Main Street rose after "
                         "protected lanes were installed there. Local officials "
                         "attribute the increase to drivers unfamiliar with the "
                         "new configuration."),
         "complicates": ("Protected lanes reduced car-bike collisions on some "
                         "streets but increased them at intersections. The "
                         "intersection effect was strongest where turn lanes "
                         "were not added alongside the protected lanes.")}},
    {"tier": "easy",
     "text1": ("Later school start times improve student alertness. Research "
               "suggests adolescents need more sleep than early bell schedules "
               "allow."),
     "stances": {
         "supports": ("Students at schools that delayed start times reported "
                      "feeling less sleepy during morning classes. Teachers "
                      "noted increased participation in first-period discussions."),
         "contradicts": ("A large survey found no change in student alertness "
                         "after start times shifted later. Many students simply "
                         "stayed up later, negating the potential sleep gain."),
         "complicates": ("Alertness improved for older teens but declined for "
                         "students with long bus commutes. Those students had "
                         "to wake even earlier to catch revised bus schedules.")}},
    {"tier": "medium",
     "text1": ("Common houseplants meaningfully improve indoor air quality. "
               "Proponents cite NASA chamber studies from the 1980s showing "
               "plants absorb volatile organic compounds."),
     "stances": {
         "supports": ("Chamber studies show several common houseplants absorb "
                      "certain airborne compounds. Peace lilies and snake "
                      "plants were among the most effective species tested."),
         "contradicts": ("Building-scale tests find plants remove far too little "
                         "of these compounds to matter. The chamber conditions "
                         "did not reflect real-room air exchange rates."),
         "complicates": ("Houseplants filter some chemicals effectively while "
                         "doing almost nothing for others. Benzene absorption "
                         "was strong, but formaldehyde removal was negligible "
                         "in typical room volumes.")}},
    {"tier": "medium",
     "text1": ("Four-day workweeks raise employee productivity. Companies "
               "adopting the schedule report maintained or increased output "
               "with fewer work hours."),
     "stances": {
         "supports": ("Trial firms produced the same output in four days as "
                      "they had in five. Employees eliminated low-value "
                      "meetings and compressed focused work into core hours."),
         "contradicts": ("Weekly output fell at firms that cut to four days "
                         "without reducing total workload. The same tasks "
                         "simply took longer when compressed."),
         "complicates": ("Productivity rose for office roles but did not "
                         "improve in shift-based roles. Manufacturing and "
                         "service teams saw no gains from the compressed week.")}},
    {"tier": "easy",
     "text1": ("School gardens increase children's vegetable intake. Hands-on "
               "growing experiences make students more willing to try the "
               "produce they helped cultivate."),
     "stances": {
         "supports": ("Students at schools with gardens reported eating more "
                      "vegetables each week. Cafeteria data confirmed higher "
                      "salad-bar selection on garden-harvest days."),
         "contradicts": ("Intake surveys showed no difference between garden "
                         "and non-garden schools. The garden effect did not "
                         "persist through summer break."),
         "complicates": ("Garden students ate more vegetables at school but "
                         "not at home. The increase was limited to meals where "
                         "garden produce was served directly.")}},
    {"tier": "medium",
     "text1": ("Cities should convert vacant lots into pocket parks. Small "
               "green spaces can revitalize neighborhoods at relatively low "
               "cost."),
     "stances": {
         "supports": ("Neighborhoods that added pocket parks reported rising "
                      "resident satisfaction. Property values near new parks "
                      "increased modestly within two years."),
         "contradicts": ("Several converted lots fell into disrepair because "
                         "upkeep lapsed after opening. Municipal maintenance "
                         "budgets did not account for the new acreage."),
         "complicates": ("Pocket parks lifted satisfaction on quiet streets "
                         "while drawing noise complaints on busy ones. Evening "
                         "use patterns differed sharply by surrounding land use.")}},
    {"tier": "hard",
     "text1": ("Automated essay scoring is reliable enough for college "
               "placement decisions. Machine learning models now match human "
               "readers on holistic rubric scores."),
     "stances": {
         "supports": ("On double-scored samples, machine-human agreement "
                      "matches human-human agreement. The system processes "
                      "thousands of essays in minutes without fatigue."),
         "contradicts": ("Adversarial essays padded with sophisticated "
                         "gibberish earned passing machine scores. The models "
                         "rewarded vocabulary and length over coherence."),
         "complicates": ("The software agrees with human readers on structure "
                         "but penalizes unconventional yet valid arguments. "
                         "Creative rhetorical choices were scored lower than "
                         "formulaic five-paragraph templates.")}},
    {"tier": "hard",
     "text1": ("Four-day school weeks harm student achievement. Compressing "
               "instructional time into fewer days reduces learning "
               "opportunities."),
     "stances": {
         "supports": ("Test scores dipped in districts after the switch to "
                      "four days. The decline was most pronounced in math "
                      "and among younger students."),
         "contradicts": ("Districts on four-day weeks matched five-day "
                         "districts' scores. Longer daily blocks allowed "
                         "deeper project-based work."),
         "complicates": ("Scores held steady overall but fell for students "
                         "without reliable home internet. Those students lost "
                         "the fifth day of school-based connectivity.")}},
]

MAIN_IDEA_ITEMS = [
    {"tier": "easy",
     "passage": ("Maplewood's public library has started a tool-lending program. "
                 "Residents can borrow drills, saws, and sewing machines the way they "
                 "borrow books. The program is funded by a small city grant and run "
                 "by two librarians. In its first year, more than four hundred "
                 "households borrowed at least one tool."),
     "correct": "Maplewood's library lends tools to residents, and many households use the service.",
     "too_narrow": "More than four hundred households borrowed tools in the first year.",
     "not_stated": "Tool-lending programs are common throughout the region.",
     "contradicts": "The library's tool program is funded by the state government."},
    {"tier": "easy",
     "passage": ("A retired mail carrier in Cedar Falls turned his old route notes "
                 "into a small book about the neighborhood's dogs. Each entry names "
                 "the dog, describes its bark, and records where it likes to nap. "
                 "The self-published booklet sold out its first printing at the "
                 "hardware store."),
     "correct": "A carrier's detailed route observations became a popular little book.",
     "too_narrow": "The booklet's first printing sold out at a hardware store.",
     "not_stated": "Cedar Falls requires all dogs to be registered.",
     "contradicts": "The carrier discarded his route notes upon retiring."},
    {"tier": "medium",
     "passage": ("The village clock has run four minutes slow since 1971, and "
                 "residents prefer it that way. Twice, repair offers promised exact "
                 "timekeeping; twice, petitions preserved the drift. Its keeper says "
                 "the lag grants everyone a small grace period they can rely on."),
     "correct": "A flawed town clock survives because residents treasure its familiar imperfection.",
     "too_narrow": "The village clock has been four minutes slow since 1971.",
     "not_stated": "The clockkeeper is appointed by the mayor.",
     "contradicts": "Repairs corrected the clock's drift in the 1990s."},
    {"tier": "medium",
     "passage": ("When a new concrete span opened near the old Meadowbrook bridge, "
                 "the covered bridge was slated for demolition. Residents organized, "
                 "raised restoration funds, and reopened it as a pedestrian walkway. "
                 "It now anchors an annual river festival."),
     "correct": "Community organizing gave a condemned bridge a second life as a public space.",
     "too_narrow": "Residents raised money to restore the Meadowbrook bridge.",
     "not_stated": "Covered bridges attract more tourists than modern bridges.",
     "contradicts": "County officials demolished the bridge soon after the new span opened."},
    {"tier": "hard",
     "passage": ("Historians once credited crop rotation alone for the region's "
                 "medieval soil recovery. Recent pollen analysis suggests a second "
                 "factor: as wetlands were drained, nitrogen-rich sediments spread "
                 "onto fields during floods. The revision does not diminish "
                 "rotation's role; it widens the cast of causes."),
     "correct": "New evidence points to overlapping causes behind a known agricultural recovery.",
     "too_narrow": "Pollen analysis identified nitrogen-rich sediments on flood-exposed fields.",
     "not_stated": "Wetland drainage began centuries before crop rotation.",
     "contradicts": "Crop rotation contributed nothing to the soil recovery."},
    {"tier": "hard",
     "passage": ("For decades, scholars debated whether the astronomer's late "
                 "notebooks showed hesitation or confidence about her comet's "
                 "orbit. The notebooks themselves burned in a 1911 archive fire, "
                 "and the debate ran on memory alone. A recently cataloged "
                 "observatory ledger, her assistant's daily log, now records her "
                 "recalculating the orbit nightly for six weeks before announcing "
                 "it, settling the question toward deliberate caution."),
     "correct": "A newly found record resolves an old debate about an astronomer's certainty.",
     "too_narrow": "The ledger records six weeks of nightly recalculation before the announcement.",
     "not_stated": "The 1911 fire destroyed most of the city's archives.",
     "contradicts": "The notebooks survive intact in a private collection."},
]

CLAIM_EVIDENCE_TOPICS = [
    {"tier": "easy",
     "context": ("Researchers surveyed elementary and middle schools across three "
                 "districts, comparing morning test performance between students who "
                 "ate breakfast at home or school and those who did not."),
     "claim": "Students who eat breakfast before school perform better on morning tests.",
     "support": lambda n, hi, lo: (
         f"In a study of {n} schools, students who ate breakfast averaged {hi}% on "
         f"morning tests compared with {lo}% among students who skipped breakfast."),
     "wrong_kinds": [
         lambda n, hi, lo: f"Students reported that breakfast foods taste better than vending-machine snacks.",
         lambda n, hi, lo: f"Afternoon test scores were nearly identical across breakfast habits.",
         lambda n, hi, lo: f"Breakfast programs cost schools about two dollars per student per week."]},
    {"tier": "medium",
     "context": ("A cognitive science lab placed identical desk plants in half of "
                 "the workstations in an open-plan office. Over six weeks, employees "
                 "completed timed proofreading tasks at their desks."),
     "claim": "Office workers focus better when plants are visible at their desks.",
     "support": lambda n, hi, lo: (
         f"Across {n} offices, workers with desk plants completed a proofreading task "
         f"{hi - lo}% faster than workers without them."),
     "wrong_kinds": [
         lambda n, hi, lo: f"Most workers said they prefer plants to posters when decorating.",
         lambda n, hi, lo: f"Plants reduced measured noise levels slightly in open offices.",
         lambda n, hi, lo: f"The most common desk plants cost under ten dollars each."]},
    {"tier": "medium",
     "context": ("A police department partnered with neighborhood associations to "
                 "install watch signs on randomly selected blocks. Crime reports were "
                 "tracked for eighteen months before and after installation."),
     "claim": "Neighborhood watch signs reduce daytime break-ins.",
     "support": lambda n, hi, lo: (
         f"Blocks displaying {n} new signs saw reported daytime break-ins fall to "
         f"{lo} per year, down from {hi}, while sign-free blocks stayed flat."),
     "wrong_kinds": [
         lambda n, hi, lo: f"Residents on signed blocks said they feel safer walking at night.",
         lambda n, hi, lo: f"The average sign costs about forty dollars to produce and install.",
         lambda n, hi, lo: f"Nighttime break-ins fell across the whole city during the study."]},
    {"tier": "hard",
     "context": ("A university sleep lab recruited varsity basketball players for a "
                 "two-week protocol. Baseline free-throw percentages were recorded, "
                 "then players added ninety minutes to their nightly sleep."),
     "claim": "Extending sleep improves free-throw accuracy in young basketball players.",
     "support": lambda n, hi, lo: (
         f"Players who extended sleep for {n} nights made {hi}% of free throws in "
         f"post-tests, up from a {lo}% baseline measured beforehand."),
     "wrong_kinds": [
         lambda n, hi, lo: f"Players reported enjoying later wake times during the extension period.",
         lambda n, hi, lo: f"Taller players tended to have higher shooting percentages overall.",
         lambda n, hi, lo: f"Practice minutes per week were similar across all players studied."]},
    {"tier": "hard",
     "context": ("A consumer-safety lab tested warning-label formats with adults "
                 "who read product information in either a single language or a "
                 "bilingual format. Recall was measured after a short delay."),
     "claim": "Bilingual labels make product warnings easier to remember.",
     "support": lambda n, hi, lo: (
         f"After {n} minutes with bilingual warning labels, participants recalled "
         f"{hi}% of key hazards, versus {lo}% for single-language labels."),
     "wrong_kinds": [
         lambda n, hi, lo: f"Participants rated the bilingual labels as more attractive overall.",
         lambda n, hi, lo: f"Print shops charge slightly more for two-language packaging.",
         lambda n, hi, lo: f"Hazard symbols alone produced the fastest recognition times."]},
]

INFERENCE_ITEMS = [
    {"tier": "easy",
     "passage": ("The Cedar Grove gallery displays paintings only from Tuesday "
                 "through Saturday. Admission is free on Wednesdays. The gallery "
                 "closes each evening at 6 p.m., but on the first Friday of each "
                 "month it stays open until 9 p.m. for a reception."),
     "correct": "A visitor who wants free admission should go on a Wednesday.",
     "wrongs": ["The gallery is open every day of the week.",
                "Admission is always free at the gallery.",
                "The gallery displays sculptures as well as paintings."]},
    {"tier": "easy",
     "passage": ("The Willow Creek plant nursery refunds any tree that fails to "
                 "leaf out by June 1. The nursery closes every Sunday. Customers "
                 "who purchase a tree in March can return it for a full refund "
                 "through the end of May if it has not leafed out."),
     "correct": "A customer cannot buy a refund-eligible tree there on a Sunday.",
     "wrongs": ["The nursery sells only trees.",
                "Refunds require a written request.",
                "The nursery opens late on Sundays."]},
    {"tier": "easy",
     "passage": ("The Millstone bakery sells rye bread only on Fridays and "
                 "Saturdays. On Saturdays, the bakery closes at noon. The rye "
                 "loaves typically sell out within an hour of opening."),
     "correct": "On some days the bakery sells rye bread before noon.",
     "wrongs": ["Rye bread sells out before noon on Fridays.",
                "The bakery closes at noon on both Friday and Saturday.",
                "The bakery sells rye bread on Sundays."]},
    {"tier": "medium",
     "passage": ("Every locker in Row C of the downtown station opens with a "
                 "physical key, not a code. Over winter break, exactly half of "
                 "the Row C keys were replaced with new ones. The station manager "
                 "kept the original keys in a locked drawer in the office."),
     "correct": "At least some lockers in Row C use keys made before winter break.",
     "wrongs": ["No locker in Row C opens with a key.",
                "Every key for Row C was replaced over winter break.",
                "Some lockers in Row C open with codes."]},
    {"tier": "medium",
     "passage": ("The campus shuttle runs between the north and south campuses "
                 "every twenty minutes. The first shuttle leaves the north campus "
                 "at 7:10 a.m. Service continues until the final departure at "
                 "10:50 p.m. from the south campus."),
     "correct": "A shuttle departs the north campus at 7:30 a.m.",
     "wrongs": ["Shuttles leave both campuses at 7:10 a.m.",
                "The shuttle runs every twelve minutes.",
                "The last shuttle leaves after midnight."]},
    {"tier": "medium",
     "passage": ("Members who join the Ridgeview club after March pay a reduced "
                 "initiation fee, but every member pays the same annual dues "
                 "each January. The dues cover access to the pool, courts, and "
                 "fitness center. Late payments incur a small administrative fee."),
     "correct": "Two members who joined in different years pay the same January dues.",
     "wrongs": ["Members who joined earliest pay lower annual dues.",
                "The initiation fee is refunded every January.",
                "No member pays an initiation fee."]},
    {"tier": "hard",
     "passage": ("Every novel on the library's special-collections shelf is "
                 "either historical fiction or a mystery. All the mysteries were "
                 "published after 1990, but some historical fiction dates from "
                 "earlier decades. The collection was curated to show the "
                 "evolution of both genres over time."),
     "correct": "Any book on the shelf published before 1990 is historical fiction.",
     "wrongs": ["Some mysteries on the shelf were published before 1990.",
                "Every historical novel on the shelf was published after 1990.",
                "No book on the shelf combines history and mystery elements."]},
    {"tier": "hard",
     "passage": ("Of the five speakers scheduled for the symposium, three "
                 "discuss geology and no two talks overlap. The two non-geology "
                 "talks run back to back in the afternoon session. A moderator "
                 "introduces each speaker and fields audience questions."),
     "correct": "The schedule includes a stretch of at least two consecutive talks with no geology speaker.",
     "wrongs": ["No two geology talks ever run consecutively.",
                "Exactly two speakers discuss geology.",
                "All five talks overlap at some point."]},
]

BOUNDARY_CLAUSES = [
    ("The bakery opens at dawn", "its ovens glow before sunrise"),
    ("The ferry leaves every hour", "the dock fills up quickly"),
    ("Rain flooded the lower field", "the festival moved to the gymnasium"),
    ("The clock tower chimes at noon", "shopkeepers set their watches by it"),
    ("Volunteers repainted the community center", "neighbors donated most of the supplies"),
    ("The trail switchbacks up the ridge", "hikers gain a thousand feet by lunchtime"),
    ("The observatory opens to the public on Fridays", "volunteers staff the telescopes"),
    ("Snow closed the mountain pass", "mail trucks took the valley route"),
    ("The choir rehearses in the library basement", "the acoustics surprise first-time visitors"),
    ("Bees pollinate the orchard each May", "the harvest follows within the month"),
    ("The night market closes at midnight", "vendors begin packing an hour earlier"),
    ("A cold snap cracked the fountain", "the parks crew covered it through winter"),
]

INFINITIVE_VERBS = [
    ("extend", "extending", "extended", "extends"),
    ("review", "reviewing", "reviewed", "reviews"),
    ("postpone", "postponing", "postponed", "postpones"),
    ("revise", "revising", "revised", "revises"),
    ("renegotiate", "renegotiating", "renegotiated", "renegotiates"),
    ("survey", "surveying", "surveyed", "surveys"),
    ("restore", "restoring", "restored", "restores"),
    ("draft", "drafting", "drafted", "drafts"),
]
AGREEMENT_SUBJECTS = [
    "the planning board",
    "the school's principals",
    "each department head",
    "the tournament organizers",
    "the harbor committee",
    "every regional manager",
    "the museum's trustees",
    "both co-chairs",
]

COMPLEX_SUBJECTS = [
    "the committee members along with the chair",
    "neither the director nor the assistants",
    "the data and the analysis",
    "either the proposal or the amendments",
    "a variety of factors",
    "the number of applicants",
    "the majority of the board",
    "each of the proposals",
]

AGREEMENT_VERBS = [
    ("approve", "approves"),
    ("reject", "rejects"),
    ("support", "supports"),
    ("oppose", "opposes"),
    ("review", "reviews"),
    ("modify", "modifies"),
    ("delay", "delays"),
    ("accept", "accepts"),
]

TENSE_TEMPLATES = [
    {
        "prompt": ("By the time the committee ______ its report, the deadline "
                   "will have passed.\n\nWhich choice completes the text so that it "
                   "conforms to the conventions of Standard English?"),
        "correct": "submits",
        "wrongs": ["submit", "submitted", "will submit"],
        "expl": ("Future perfect 'will have passed' sets a future reference point; "
                 "the subordinate clause requires present tense 'submits' to indicate "
                 "an action completed before that future moment.")
    },
    {
        "prompt": ("Had the board ______ the amendment earlier, the vote "
                   "would have proceeded differently.\n\nWhich choice completes the text so that it "
                   "conforms to the conventions of Standard English?"),
        "correct": "reviewed",
        "wrongs": ["review", "reviews", "reviewing"],
        "expl": ("Counterfactual past perfect requires 'had + past participle' "
                 "('had reviewed'); the other forms create tense mismatches.")
    },
    {
        "prompt": ("The analyst recommended that the policy ______ immediately.\n\n"
                   "Which choice completes the text so that it conforms to "
                   "the conventions of Standard English?"),
        "correct": "be implemented",
        "wrongs": ["is implemented", "implements", "implemented"],
        "expl": ("Mandative subjunctive after 'recommended that' requires "
                 "bare infinitive 'be implemented'; indicative forms are ungrammatical here.")
    },
    {
        "prompt": ("Not only ______ the data support the hypothesis, but it "
                   "also suggests a new mechanism.\n\nWhich choice completes the text so that it "
                   "conforms to the conventions of Standard English?"),
        "correct": "does",
        "wrongs": ["do", "did", "doing"],
        "expl": ("Inversion with 'not only' requires auxiliary 'does' for singular "
                 "subject 'the data' (treated as singular in formal usage); 'do' would "
                 "be plural agreement.")
    },
]

RELATION_CONNECTORS = {
    "consequence": ["consequently", "therefore", "as a result"],
    "contrast": ["however", "nevertheless", "by contrast"],
    "addition": ["moreover", "furthermore", "likewise"],
    "concession": ["nevertheless", "even so", "still"],
}
TRANSITION_SETS = [
    ("consequence", "The soil in the valley is thin and nutrient-poor",
     "farmers there have long relied on imported fertilizer"),
    ("contrast", "Winter tourism keeps the town busy through February",
     "the months of March and April remain quiet"),
    ("addition", "The new library offers free tutoring on weekdays",
     "it hosts weekend coding clubs for teenagers"),
    ("consequence", "The bridge closed for repairs",
     "commuters faced long detours for six weeks"),
    ("contrast", "The novel was panned by critics on release",
     "it found a devoted readership within a decade"),
    ("addition", "The clinic accepts walk-in patients",
     "it offers evening hours twice a week"),
    ("consequence", "Demand for the course doubled this year",
     "the department hired a second instructor"),
    ("contrast", "The recipe calls for few ingredients",
     "each step demands careful timing"),
    ("consequence", "The reservoir dropped below half capacity",
     "the city banned lawn watering through September"),
    ("contrast", "The printer produces pages quickly",
     "its ink costs run unusually high"),
    ("addition", "The trailhead gained a parking lot last spring",
     "rangers added restrooms at the summit"),
    ("consequence", "The storm knocked out the harbor lights",
     "ferry service paused until dawn"),
    ("contrast", "Critics call the plan ambitious",
     "few deny that its goals are reachable"),
    ("addition", "The bakery now ships statewide",
     "it still sells out most mornings downtown"),
    ("consequence", "Enrollment exceeded all projections",
     "two portable classrooms arrived by August"),
    ("contrast", "The recipe uses only pantry staples",
     "shoppers often make special trips for its saffron"),
]

CONCESSION_SETS = [
    ("The admission fee is undeniably steep", "the concert sold out within hours"),
    ("The hike demands eight hours of steady climbing", "families with young children attempt it every weekend"),
    ("The diner sits well off the main highway", "its booths are full every Sunday morning"),
    ("The novel runs past six hundred pages", "it reads quickly from the first chapter"),
    ("The software requires a subscription", "the library offers it free to every cardholder"),
    ("The theater seats fewer than ninety people", "its productions routinely sell out"),
    ("The course meets at seven in the morning", "its enrollment list is the longest in the department"),
    ("The shop closes at three in the afternoon", "customers line up before it opens"),
]

COLON_ITEMS = [
    ("The festival imposes one strict requirement on its food vendors",
     "all ingredients must be sourced within the county"),
    ("The committee's final report rested on a single conclusion",
     "the bridge could not be repaired at any reasonable cost"),
    ("The museum's newest wing was built around one centerpiece",
     "a restored locomotive from the city's first rail line"),
    ("The coach's halftime talk conveyed a simple message",
     "the second half would belong to whoever wanted it more"),
    ("The scholarship fund honors one core belief",
     "financial need should never decide who attends college"),
    ("The town's water ban left residents with one option",
     "gardens would have to survive on saved rainwater"),
    ("The expedition carried one non-negotiable rule",
     "no member ever hiked the final stretch alone"),
    ("The archive's donation came with a single condition",
     "the letters would remain sealed until 2050"),
]

TRANSITION_PARAGRAPHS = {
    "easy": [
        {"before": "Researchers studying the valley's agriculture have found that the soil is thin and nutrient-poor.",
         "first": "the soil lacks essential minerals",
         "second": "farmers there have long relied on imported fertilizer",
         "after": "Recent soil analyses confirm the dependency.",
         "correct": "therefore",
         "wrongs": ["however", "moreover", "nevertheless"]},
        {"before": "Winter tourism keeps the mountain town busy through February.",
         "first": "hotels and restaurants operate at full capacity",
         "second": "the months of March and April remain quiet",
         "after": "Local businesses plan their staffing around this pattern.",
         "correct": "by contrast",
         "wrongs": ["therefore", "moreover", "as a result"]},
        {"before": "The new library branch offers free tutoring on weekdays.",
         "first": "students receive help with core subjects",
         "second": "it hosts weekend coding clubs for teenagers",
         "after": "Both programs are funded by the municipal grant.",
         "correct": "moreover",
         "wrongs": ["however", "therefore", "nevertheless"]},
        {"before": "The old bridge closed for repairs last spring.",
         "first": "the main route across the river was severed",
         "second": "commuters faced long detours for six weeks",
         "after": "Traffic patterns still show the impact today.",
         "correct": "as a result",
         "wrongs": ["however", "moreover", "by contrast"]},
        {"before": "Demand for the introductory course doubled this year.",
         "first": "waitlists grew beyond the department's capacity",
         "second": "the department hired a second instructor",
         "after": "Class sizes have returned to manageable levels.",
         "correct": "consequently",
         "wrongs": ["however", "furthermore", "by contrast"]},
        {"before": "The reservoir dropped below half capacity in July.",
         "first": "water levels reached a twenty-year low",
         "second": "the city banned lawn watering through September",
         "after": "Rainfall in October finally restored normal levels.",
         "correct": "therefore",
         "wrongs": ["however", "moreover", "by contrast"]},
    ],
    "medium": [
        {"before": "The printer produces pages quickly and quietly.",
         "first": "it handles large jobs without jamming",
         "second": "its ink costs run unusually high",
         "after": "Budget-conscious departments limit color printing.",
         "correct": "however",
         "wrongs": ["therefore", "moreover", "as a result"]},
        {"before": "The trailhead gained a parking lot last spring.",
         "first": "access to the popular loop trail improved",
         "second": "rangers added restrooms at the summit",
         "after": "Visitor numbers have increased each month since.",
         "correct": "additionally",
         "wrongs": ["therefore", "however", "nevertheless"]},
        {"before": "The storm knocked out the harbor lights.",
         "first": "navigation became dangerous after dark",
         "second": "ferry service paused until dawn",
         "after": "No vessels were damaged during the outage.",
         "correct": "consequently",
         "wrongs": ["however", "furthermore", "by contrast"]},
        {"before": "Critics call the redevelopment plan ambitious.",
         "first": "the timeline alone spans a decade",
         "second": "few deny that its goals are reachable",
         "after": "The city council approved funding unanimously.",
         "correct": "nevertheless",
         "wrongs": ["therefore", "moreover", "as a result"]},
        {"before": "The bakery now ships its signature bread statewide.",
         "first": "online orders arrive from across the region",
         "second": "it still sells out most mornings downtown",
         "after": "Local customers arrive before opening to secure a loaf.",
         "correct": "even so",
         "wrongs": ["therefore", "moreover", "as a result"]},
        {"before": "Enrollment exceeded all projections for the fall term.",
         "first": "the freshman class alone grew by twelve percent",
         "second": "two portable classrooms arrived by August",
         "after": "The district plans a permanent addition next year.",
         "correct": "accordingly",
         "wrongs": ["however", "nevertheless", "by contrast"]},
    ],
    "hard": [
        {"before": "The recipe uses only pantry staples and takes twenty minutes.",
         "first": "the ingredient list is surprisingly short",
         "second": "shoppers often make special trips for its saffron",
         "after": "The spice accounts for most of the dish's cost.",
         "correct": "nevertheless",
         "wrongs": ["therefore", "furthermore", "as a result"]},
        {"before": "Automated scoring matches human readers on holistic rubrics.",
         "first": "the models process thousands of essays in minutes",
         "second": "adversarial essays padded with gibberish earned passing scores",
         "after": "The discrepancy has prompted calls for human review.",
         "correct": "however",
         "wrongs": ["therefore", "moreover", "consequently"]},
        {"before": "Four-day school weeks maintain overall test scores.",
         "first": "longer daily blocks allow deeper project work",
         "second": "scores fell for students without reliable home internet",
         "after": "Equity concerns have stalled statewide adoption.",
         "correct": "yet",
         "wrongs": ["therefore", "moreover", "consequently"]},
        {"before": "The software requires a subscription for full functionality.",
         "first": "the professional tier costs hundreds per year",
         "second": "the library offers it free to every cardholder",
         "after": "Patrons save hundreds annually on design tools.",
         "correct": "still",
         "wrongs": ["therefore", "moreover", "as a result"]},
        {"before": "Houseplants absorb certain airborne compounds in sealed chambers.",
         "first": "chamber studies show measurable uptake of VOCs",
         "second": "building-scale tests find plants remove far too little to matter",
         "after": "Real-room air exchange overwhelms the plants' capacity.",
         "correct": "however",
         "wrongs": ["therefore", "furthermore", "consequently"]},
        {"before": "Weekly output fell at firms that cut to four days without reducing workload.",
         "first": "employees reported higher stress and fatigue",
         "second": "the same tasks simply took longer when compressed",
         "after": "Productivity gains require workload redesign, not just schedule changes.",
         "correct": "in fact",
         "wrongs": ["therefore", "however", "nevertheless"]},
    ],
}

BOUNDARY_PARAGRAPHS = {
    "easy": [
        {"text": 'The bakery opens at ______ its ovens are lit hours earlier.',
         "correct": 'dawn, but',
         "wrongs": ['dawn but,', 'dawn,', 'dawn'],
         "expl": "Two complete sentences can be joined by a comma plus 'but'."},
        {"text": 'The ferry leaves every ______ the dock fills up quickly.',
         "correct": 'hour, and',
         "wrongs": ['hour and,', 'hour,', 'hour'],
         "expl": "Two complete sentences can be joined by a comma plus 'and'."},
        {"text": 'After the rain finally ______ the festival resumed.',
         "correct": 'stopped,',
         "wrongs": ['stopped;', 'stopped.', 'stopped:'],
         "expl": 'An introductory dependent clause is followed by a comma.'},
        {"text": 'Volunteers painted the community ______ neighbors donated the supplies.',
         "correct": 'center, and',
         "wrongs": ['center and,', 'center,', 'center'],
         "expl": "Two complete sentences can be joined by a comma plus 'and'."},
    ],
    "medium": [
        {"text": 'The trail climbs steeply for three ______ hikers are rewarded with a view of the whole valley.',
         "correct": 'miles, but',
         "wrongs": ['miles but,', 'miles,', 'miles'],
         "expl": "A comma plus 'but' joins the two complete sentences."},
        {"text": 'Snow closed the mountain ______ mail trucks took the valley route.',
         "correct": 'pass, so',
         "wrongs": ['pass so,', 'pass,', 'pass'],
         "expl": "A comma plus 'so' joins the two complete sentences."},
        {"text": 'When the museum reopened in ______ visitors lined up around the block.',
         "correct": 'May,',
         "wrongs": ['May;', 'May.', 'May:'],
         "expl": "The opening 'When' clause is dependent and needs only a comma."},
        {"text": 'The choir rehearses in a stone ______ its acoustics surprise first-time visitors.',
         "correct": 'basement;',
         "wrongs": ['basement,', 'basement', 'basement, and,'],
         "expl": 'A semicolon joins two complete sentences.'},
    ],
    "hard": [
        {"text": 'Wood frogs survive winter in a startling ______ freeze nearly solid, stop breathing, and then thaw in spring.',
         "correct": 'way: they',
         "wrongs": ['way, they', 'way they', 'way; and they'],
         "expl": "A colon introduces the explanation of the 'startling way'."},
        {"text": 'The team expected the ancient ink to contain only ______ chemical analysis revealed traces of lead as well.',
         "correct": 'soot; however,',
         "wrongs": ['soot, however,', 'soot however,', 'soot, however'],
         "expl": "'However' cannot join two sentences with commas alone."},
        {"text": "The architect's best-known building, a library completed in ______ still draws students of design.",
         "correct": '1962,',
         "wrongs": ['1962', '1962;', '1962:'],
         "expl": 'The second comma closes the description between subject and verb.'},
        {"text": 'Although astronomers had predicted that the comet would break apart near the ______ it emerged intact.',
         "correct": 'Sun,',
         "wrongs": ['Sun;', 'Sun.', 'Sun:'],
         "expl": 'Everything before the blank is a dependent clause.'},
        {"text": 'The researchers tracked three long-distance ______ the Arctic tern, the bar-tailed godwit, and the sooty shearwater.',
         "correct": 'migrants:',
         "wrongs": ['migrants;', 'migrants.', 'migrants'],
         "expl": 'A colon introduces a list after a complete sentence.'},
        {"text": 'The novelist revised her manuscript eleven ______ her editor, by contrast, had thought the second draft was ready.',
         "correct": 'times;',
         "wrongs": ['times,', 'times', 'times, while,'],
         "expl": 'Two complete sentences need a semicolon here.'},
    ],
}

FSS_PARAGRAPHS = {
    "easy": [
        {"text": ("Facing a budget shortfall, the planning board voted to "
                  "______ the construction deadline by six months. The "
                  "extension gives contractors breathing room."),
         "correct": "extend",
         "wrongs": ["extending", "extended", "extends"],
         "expl": "After 'to' used as an infinitive marker, English requires the base verb form 'extend', not a participle or conjugated form."},
        {"text": ("To address the backlog, the committee decided to "
                  "______ all pending applications this week. Volunteers "
                  "will assist with the review."),
         "correct": "review",
         "wrongs": ["reviewing", "reviewed", "reviews"],
         "expl": "The infinitive 'to review' requires the base form; 'reviewing' is a participle and 'reviewed'/'reviews' are conjugated."},
        {"text": ("Because the venue was unavailable, the organizers had to "
                  "______ the event to next month. Ticket holders were "
                  "notified immediately."),
         "correct": "postpone",
         "wrongs": ["postponing", "postponed", "postpones"],
         "expl": "The modal phrase 'had to' takes the bare infinitive 'postpone'; other forms are ungrammatical here."},
        {"text": ("After the auditor's findings, the director agreed to "
                  "______ the budget projections. The revised numbers "
                  "reflect actual costs."),
         "correct": "revise",
         "wrongs": ["revising", "revised", "revises"],
         "expl": "The infinitive 'to revise' requires the base form 'revise'; 'revising' is a gerund and 'revised'/'revises' are conjugated."},
    ],
    "medium": [
        {"text": ("The committee members along with the chair ______ the "
                  "proposal after reviewing the data. Their support was "
                  "unanimous."),
         "correct": "approve",
         "wrongs": ["approves", "has approved", "is approving"],
         "expl": "The subject 'the committee members along with the chair' is plural (the phrase 'along with' does not change the number of the head noun 'members'), requiring the base verb form 'approve'."},
        {"text": ("Neither the director nor the assistants ______ the "
                  "recommendation. Only the board can authorize it."),
         "correct": "oppose",
         "wrongs": ["opposes", "has opposed", "is opposing"],
         "expl": "With 'neither...nor', the verb agrees with the closer subject 'assistants' (plural), so the base form 'oppose' is required."},
        {"text": ("The data and the analysis ______ the hypothesis. Further "
                  "studies will test the prediction."),
         "correct": "support",
         "wrongs": ["supports", "has supported", "is supporting"],
         "expl": "The compound subject 'the data and the analysis' is plural, taking the base verb form 'support'."},
        {"text": ("Either the proposal or the amendments ______ the "
                  "deadline. The committee will vote tomorrow."),
         "correct": "delay",
         "wrongs": ["delays", "has delayed", "is delaying"],
         "expl": "With 'either...or', the verb agrees with the closer subject 'amendments' (plural), requiring the base form 'delay'."},
    ],
    "hard": [
        {"text": 'Dismissed for decades as a minor work, ______',
         "correct": 'the poem is now considered central to her legacy.',
         "wrongs": ['scholars now consider the poem central to her legacy.', 'her legacy, scholars now argue, centers on the poem.', 'there is now a belief that the poem is central to her legacy.'],
         "expl": "The opening modifier describes the poem, so 'the poem' must come right after the comma."},
        {"text": "The collection of letters that the two naturalists exchanged during their expeditions ______ how each refined the other's theories.",
         "correct": 'reveals',
         "wrongs": ['reveal', 'have revealed', 'are revealing'],
         "expl": "The subject is the singular 'collection', not 'letters' or 'expeditions'."},
        {"text": 'Among the artifacts recovered from the ancient shipwreck ______ a bronze device that modeled the motions of the planets.',
         "correct": 'was',
         "wrongs": ['were', 'are', 'have been'],
         "expl": "The sentence is inverted: the singular subject 'a bronze device' follows the verb."},
        {"text": 'Several ______ show that the songs of this sparrow vary from one valley to the next.',
         "correct": "researchers' recordings",
         "wrongs": ["researcher's recordings", "researchers recording's", "researchers' recording's"],
         "expl": "'Several researchers' is a plural possessive, and 'recordings' is a plain plural."},
        {"text": 'Octopuses can change color in a fraction of a second, ______ them to vanish against rock or coral.',
         "correct": 'allowing',
         "wrongs": ['allows', 'allow', 'it allows'],
         "expl": "A participle attaches the result to the main clause. 'It allows' would create a comma splice."},
        {"text": 'By the time the space telescope finally launched, engineers ______ its mirror for more than a decade.',
         "correct": 'had been testing',
         "wrongs": ['have been testing', 'will have tested', 'are testing'],
         "expl": 'The testing continued up to a past event, which calls for the past perfect progressive.'},
        {"text": "The team's hypothesis, that certain soil bacteria help seedlings survive droughts, ______ supported by three field trials.",
         "correct": 'has been',
         "wrongs": ['have been', 'were', 'being'],
         "expl": "The subject is the singular 'hypothesis'; the clause between the commas does not change its number."},
        {"text": "Each of the murals that line the station's two platforms ______ a different decade of the city's history.",
         "correct": 'depicts',
         "wrongs": ['depict', 'have depicted', 'are depicting'],
         "expl": "'Each' is singular, whatever plural nouns follow it."},
    ],
}

SYNTHESIS_FACTS = [
    {"subject": "Juniper Labs", "year1": 2009, "product": "water filter",
     "award": "Green Prize", "year2": 2021},
    {"subject": "Harbor Robotics", "year1": 2015, "product": "dock crane",
     "award": "Innovation Medal", "year2": 2023},
    {"subject": "Bluebird Press", "year1": 2011, "product": "large-print readers",
     "award": "Literacy Award", "year2": 2020},
    {"subject": "Cedarline Optics", "year1": 2013, "product": "trail binoculars",
     "award": "Designers' Circle Prize", "year2": 2022},
    {"subject": "Mossgrove Farms", "year1": 2016, "product": "drought-tolerant barley",
     "award": "Soil Stewardship Medal", "year2": 2024},
    {"subject": "Lantern Audio", "year1": 2010, "product": "classroom listening kits",
     "award": "Access Prize", "year2": 2019},
    {"subject": "Quarry Street Games", "year1": 2018, "product": "cooperative board game",
     "award": "Playmakers Award", "year2": 2025},
    {"subject": "Northgate Mapping", "year1": 2012, "product": "flood-risk atlas",
     "award": "Civic Data Prize", "year2": 2021},
]


def _pick_frame(rng, difficulty):
    pool = WIC_FRAMES.get(difficulty)
    if not pool:
        pool = WIC_FRAMES["easy"]
    return rng.choice(pool)


def gen_words_in_context(rng, difficulty):
    frame = _pick_frame(rng, difficulty)
    correct = frame["answer"]
    choices, idx = build_choices(rng, correct, frame["distractors"])
    return {"prompt": frame["text"], "choices": list(choices), "answer_index": idx,
            "explanation": frame["explanation"]}


def gen_text_structure_purpose(rng, difficulty):
    eligible = [p for p in PURPOSE_PASSAGES if p["tier"] == difficulty] or \
               [p for p in PURPOSE_PASSAGES if p["tier"] == "easy"]
    item = rng.choice(eligible)
    choices, idx = build_choices(rng, item["correct"], item["distractors"])
    prompt = item["passage"] + "\n\nWhich choice best states the main purpose of the text?"
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": ("The text advances a claim or description and supports it; "
                            "the other options describe structures or goals the text "
                            "does not pursue.")}


def gen_cross_text_connections(rng, difficulty):
    eligible = [e for e in CTC_ENTRIES if e["tier"] == difficulty] or CTC_ENTRIES
    entry = rng.choice(eligible)
    stance = rng.choice(list(entry["stances"].keys()))
    text2 = entry["stances"][stance]
    descriptors = {
        "supports": "by citing evidence consistent with Text 1's claim",
        "contradicts": "by presenting a result that goes against Text 1's claim",
        "complicates": "by showing that Text 1's claim holds only in part",
    }
    correct = f"It responds to Text 1 {descriptors[stance]}"
    distract_map = [k for k in descriptors if k != stance]
    distractors = [f"It responds to Text 1 {descriptors[k]}" for k in distract_map]
    distractors.append("It restates Text 1 without adding any new information")
    prompt = (f"Text 1: {entry['text1']}\nText 2: {text2}\n\nBased on the texts, how "
              f"does the author of Text 2 respond to the claim in Text 1?")
    choices, idx = build_choices(rng, correct, distractors)
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": f"Text 2 {stance} Text 1: {descriptors[stance][3:]}."}


def gen_central_ideas_details(rng, difficulty):
    eligible = [i for i in MAIN_IDEA_ITEMS if i["tier"] == difficulty] or MAIN_IDEA_ITEMS
    item = rng.choice(eligible)
    correct = item["correct"]
    distractors = [item["not_stated"], item["too_narrow"], item["contradicts"]]
    prompt = item["passage"] + "\n\nWhich choice best states the main idea of the text?"
    choices, idx = build_choices(rng, correct, distractors)
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": ("The main idea covers the whole passage; one option is a "
                            "single supporting detail, one introduces information the "
                            "text never states, and one conflicts with the text.")}


def gen_command_of_evidence(rng, difficulty):
    eligible = [t for t in CLAIM_EVIDENCE_TOPICS if t["tier"] == difficulty] or CLAIM_EVIDENCE_TOPICS
    topic = rng.choice(eligible)
    n = rng.randrange(20, 60, 2)
    gap = rng.randint(4, 9)
    hi = rng.randint(72, 84)
    lo = hi - gap
    correct = topic["support"](n, hi, lo)
    distractors = [fn(n, hi, lo) for fn in topic["wrong_kinds"]]
    prompt = (f"{topic['context']}\n\nResearcher's claim: {topic['claim']}\n\n"
              f"Which finding, if true, would most directly support the "
              f"researcher's claim?")
    choices, idx = build_choices(rng, correct, distractors)
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": ("Direct support must link the claimed behavior to the "
                            "claimed outcome with relevant measurements; the wrong "
                            "options address preference, cost, or unrelated measures.")}


def gen_inferences(rng, difficulty):
    eligible = [i for i in INFERENCE_ITEMS if i["tier"] == difficulty] or INFERENCE_ITEMS
    item = rng.choice(eligible)
    correct = item["correct"]
    prompt = item["passage"] + "\n\nWhich choice must be true according to the text?"
    choices, idx = build_choices(rng, correct, item["wrongs"])
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": ("Only one option follows necessarily from the stated "
                            "facts; the others contradict a fact, overstate it, or "
                            "introduce information the text does not give.")}


def gen_sentence_boundaries(rng, difficulty):
    pool = BOUNDARY_PARAGRAPHS.get(difficulty) or BOUNDARY_PARAGRAPHS["easy"]
    item = rng.choice(pool)
    prompt = (f"{item['text']}\n\nWhich choice completes the text so that it "
              f"conforms to the conventions of Standard English?")
    choices, idx = build_choices(rng, item["correct"], item["wrongs"])
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": item["expl"]}


def gen_form_structure_sense(rng, difficulty):
    pool = FSS_PARAGRAPHS.get(difficulty) or FSS_PARAGRAPHS["easy"]
    item = rng.choice(pool)
    # The item has a paragraph with a blank, correct answer, and distractors
    prompt = (f"{item['text']}\n\nWhich choice completes the text so that it "
              f"conforms to the conventions of Standard English?")
    correct = item["correct"]
    distractors = item["wrongs"]
    expl = item["expl"]
    choices, idx = build_choices(rng, correct, distractors)
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": expl}


def gen_transitions(rng, difficulty):
    pool = TRANSITION_PARAGRAPHS.get(difficulty) or TRANSITION_PARAGRAPHS["easy"]
    item = rng.choice(pool)
    before = item["before"]
    first = item["first"]
    second = item["second"]
    after = item.get("after", "")
    correct = item["correct"]
    distractors = item["wrongs"]
    second_lower = second[0].lower() + second[1:]
    prompt = (f"{before} {first}; ______, {second_lower}. {after}\n\n"
              f"Which transition best completes the text?")
    expl = (f"The text shows a logical relationship, so a transition such as "
            f"'{correct}' is required; the other options signal different "
            f"relationships.")
    choices, idx = build_choices(rng, correct, distractors)
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": expl}


SYNTHESIS_HARD = [
    {"notes": ["Wood frogs and spring peepers are North American frogs.",
               "Both can survive partial freezing in winter.",
               "Wood frogs rely mainly on glucose as a cryoprotectant.",
               "Spring peepers also rely mainly on glucose.",
               "Wood frogs range as far north as Alaska; spring peepers do not."],
     "goals": ["emphasize a similarity between the two species",
               "emphasize a difference between the two species"],
     "choices": [
         "Although their ranges differ, wood frogs and spring peepers both rely mainly on glucose to survive partial freezing.",
         "Although both can survive partial freezing, wood frogs, unlike spring peepers, range as far north as Alaska.",
         "While wood frogs, which range as far north as Alaska, rely mainly on glucose, they can survive partial freezing.",
         "Like other North American frogs, wood frogs have a range, but theirs extends as far north as Alaska."]},
    {"notes": ["Lena Ortiz is a ceramic artist.", "Her series Tidelines was completed in 2019.",
               "The series consists of 40 porcelain bowls.",
               "Each glaze includes ash from seaweed gathered near her home.",
               "Because the ash varies, no two bowls are the same color."],
     "goals": ["explain why the bowls differ in color",
               "introduce the series to an audience unfamiliar with the artist"],
     "choices": [
         "Because the seaweed ash in their glazes varies, no two of the bowls in Tidelines are the same color.",
         "Tidelines, completed in 2019 by ceramic artist Lena Ortiz, is a series of 40 porcelain bowls.",
         "Ortiz gathered seaweed near her home, so the 40 bowls in Tidelines were completed in 2019.",
         "Though no two of them are the same color, all 40 bowls in Ortiz's series are porcelain."]},
    {"notes": ["Researchers tested whether street trees lower summer pavement temperature.",
               "They measured 60 city blocks in July.",
               "Shaded pavement averaged 11 degrees Celsius cooler than unshaded pavement.",
               "The measurements were all taken at midday.",
               "The researchers did not measure nighttime temperatures."],
     "goals": ["present the study's main finding", "identify a limitation of the study"],
     "choices": [
         "In a July study of 60 city blocks, shaded pavement averaged 11 degrees Celsius cooler than unshaded pavement at midday.",
         "Because all measurements were taken at midday, the study cannot show whether trees affect pavement temperature at night.",
         "Researchers measured 60 city blocks in July to test whether street trees lower summer pavement temperature.",
         "Although nighttime temperatures were not measured, shaded pavement stayed 11 degrees Celsius cooler all day."]},
]


def gen_rhetorical_synthesis(rng, difficulty):
    if difficulty == "hard":
        item = rng.choice(SYNTHESIS_HARD)
        g = rng.randrange(2)
        notes = "\n".join("\u2022 " + n for n in item["notes"])
        prompt = (f"While researching a topic, a student has taken the following notes:\n"
                  f"{notes}\n\nThe student wants to {item['goals'][g]}. Which choice most "
                  f"effectively uses information from the notes to accomplish this goal?")
        correct = item["choices"][g]
        choices, idx = build_choices(rng, correct, [c for c in item["choices"] if c != correct])
        return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
                "explanation": f"Only this choice is accurate to the notes and serves the goal: to {item['goals'][g]}."}
    fact = rng.choice(SYNTHESIS_FACTS)
    notes = (f"\u2022 Company: {fact['subject']}\n"
             f"\u2022 Founded: {fact['year1']}\n"
             f"\u2022 First product: {fact['product']}\n"
             f"\u2022 Award won: {fact['award']} in {fact['year2']}")
    if difficulty == "easy":
        goal = "emphasize recognition of the company"
        correct = (f"Won the {fact['award']} in {fact['year2']}, {fact['subject']} is "
                   f"recognized for the {fact['product']} it introduced after its "
                   f"founding in {fact['year1']}.")
        distractors = [
            f"{fact['subject']} was founded in {fact['year1']} and makes the "
            f"{fact['product']}.",
            f"The {fact['product']} made by {fact['subject']} has been produced since "
            f"{fact['year2']}.",
            f"Awards such as the {fact['award']} existed well before {fact['year1']}.",
        ]
        expl = ("The goal requires foregrounding the award; only the selected option "
                "leads with it while keeping the other note facts accurate.")
    elif difficulty == "medium":
        goal = "emphasize how long ago the company was founded"
        correct = (f"Founded in {fact['year1']}, {fact['subject']} introduced the "
                   f"{fact['product']} and went on to win the {fact['award']} in "
                   f"{fact['year2']}.")
        distractors = [
            f"{fact['subject']} won the {fact['award']} in {fact['year2']} for the "
            f"{fact['product']}.",
            f"The {fact['product']} introduced by {fact['subject']} earned the "
            f"{fact['award']} in {fact['year2']}.",
            f"The {fact['award']} won by {fact['subject']} in {fact['year2']} "
            f"recognized the {fact['product']}.",
        ]
        expl = ("The goal requires leading with the founding year; the other options "
                "are factually consistent with the notes but foreground the award or "
                "product instead of the company's age.")
    else:
        goal = ("present the company's recognition as surprising given how recently "
                "it was founded")
        correct = (f"Though {fact['subject']} was founded only in {fact['year1']}, by "
                   f"{fact['year2']} its {fact['product']} had earned the "
                   f"{fact['award']}.")
        distractors = [
            f"{fact['subject']} was founded in {fact['year1']}, and in {fact['year2']} "
            f"it won the {fact['award']} for its {fact['product']}.",
            f"The {fact['award']} went to {fact['subject']} in {fact['year2']}; the "
            f"company was founded in {fact['year1']}.",
            f"{fact['subject']} introduced the {fact['product']} after {fact['year1']} "
            f"and won the {fact['award']} in {fact['year2']}.",
        ]
        expl = ("The goal requires framing the award as surprising relative to the "
                "recent founding; only the selected option sets up that contrast "
                "with 'though', while the other options list the facts neutrally.")
    prompt = (f"While researching a topic, a student has taken the following notes:\n"
              f"{notes}\n\nThe student wants to {goal}. Which choice most effectively "
              f"uses information from the notes to accomplish this goal?")
    choices, idx = build_choices(rng, correct, distractors)
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": expl}


RW_GENERATORS = {
    "words_in_context": gen_words_in_context,
    "text_structure_purpose": gen_text_structure_purpose,
    "cross_text_connections": gen_cross_text_connections,
    "central_ideas_details": gen_central_ideas_details,
    "command_of_evidence": gen_command_of_evidence,
    "inferences": gen_inferences,
    "sentence_boundaries": gen_sentence_boundaries,
    "form_structure_sense": gen_form_structure_sense,
    "transitions": gen_transitions,
    "rhetorical_synthesis": gen_rhetorical_synthesis,
}


# Harder replacements. Each tuple: text, correct, three wrong choices, explanation.
HARD_STEMS = {
    "words_in_context": "Which choice completes the text with the most logical and precise word or phrase?",
    "text_structure_purpose": "Which choice best states the main purpose of the text?",
    "cross_text_connections": "Based on the texts, how would the author of Text 2 most likely respond to Text 1?",
    "central_ideas_details": "Which choice best states the main idea of the text?",
    "command_of_evidence": "Which finding, if true, would most directly support the claim?",
    "inferences": "Which choice most logically completes the text?",
    "transitions": "Which choice completes the text with the most logical transition?",
}

RW_HARD = {
"words_in_context": [
 ("The historian does not claim that the treaty caused the region's prosperity; her argument is more ______, holding only that it removed one obstacle among many.",
  "circumscribed", ["emphatic", "speculative", "derivative"], "'Holding only' calls for a word meaning limited in scope."),
 ("Ferreira's early reviewers took the plainness of her prose for a lack of craft, but drafts show that it was ______: she cut ornament deliberately, revision after revision.",
  "cultivated", ["innate", "incidental", "imitated"], "Deliberate, repeated revision shows the plainness was developed on purpose."),
 ("Although the two datasets were gathered decades apart by teams unaware of each other, their results are strikingly ______, which makes a shared measurement error unlikely.",
  "concordant", ["provisional", "exhaustive", "disparate"], "Independent results that rule out a shared error must agree."),
 ("The committee's endorsement was so ______, hedged with conditions and exceptions, that both supporters and opponents of the plan claimed it for their side.",
  "equivocal", ["grudging", "perfunctory", "sweeping"], "Both sides can claim it only if it is ambiguous."),
 ("Far from treating the folk melodies as relics, the composer regarded them as ______ material, to be reshaped as each new piece required.",
  "malleable", ["venerable", "obsolete", "authentic"], "Material to be reshaped is malleable."),
],
"text_structure_purpose": [
 ("It is tempting to read the migration of the town's mill workers as a flight from poverty. Wage ledgers, however, show that those who left first were among the best paid. They had, it seems, saved enough to afford the risk of moving.",
  "To challenge an intuitive explanation and offer one that better fits the evidence",
  ["To show that wage ledgers are an unreliable source for studying migration", "To compare the fortunes of workers who left with those who stayed", "To argue that poverty played no part in any worker's life in the town"], "The text rejects 'flight from poverty' using ledger evidence and proposes another account."),
 ("A map that showed every pebble would be useless; it is by leaving things out that a map guides. Scientific models, argues philosopher Ines Duarte, are no different. A model's simplifications are not flaws awaiting repair but the source of its power.",
  "To use an analogy to support a view about the value of simplification",
  ["To explain the steps by which scientists repair flawed models", "To contrast the goals of mapmakers with the goals of scientists", "To question whether any model can accurately guide research"], "The map analogy supports Duarte's claim."),
 ("For years, the glow of the reef's corals at night was assumed to be a byproduct of no consequence. Then divers noticed that small crustaceans swam toward the brightest colonies, which caught more of them. What looked like an accident may be a lure.",
  "To describe an observation that prompted a reassessment of a trait",
  ["To prove that all glowing marine animals use light to feed", "To describe the chemical process that makes corals glow", "To criticize divers for relying on casual observation"], "An observation leads to reinterpreting the glow."),
 ("Critics of the new transit line point to its empty midday trains. But a line is built to the size of its busiest hour, not its quietest, and at eight in the morning riders are left standing on the platforms.",
  "To rebut a criticism by questioning the standard it relies on",
  ["To concede that the transit line was built larger than necessary", "To recommend that midday service on the line be reduced", "To compare morning ridership across several transit lines"], "The text says midday emptiness is the wrong measure."),
],
"cross_text_connections": [
 ("Text 1: Because cities with more libraries report higher literacy, building libraries is a reliable way to raise literacy.\n\nText 2: Literate populations tend to lobby for libraries. In the records of 40 towns, rises in literacy usually came before new libraries opened, not after.",
  "By suggesting that Text 1 may have the direction of cause and effect backward",
  ["By denying that there is any link between libraries and literacy", "By arguing that the literacy figures in Text 1 were measured incorrectly", "By agreeing, and adding that libraries work fastest in small towns"], "Text 2 says literacy tends to precede libraries."),
 ("Text 1: The fossil's long, hollow limb bones show that the animal could fly.\n\nText 2: Hollow bones occur in many flightless dinosaurs. Flight requires, at minimum, wing surfaces large enough to support the body, and this specimen preserves no evidence either way.",
  "By arguing that the evidence cited is not enough to establish the conclusion",
  ["By asserting that the animal was certainly unable to fly", "By disputing that the fossil's limb bones are hollow", "By proposing that the specimen is not a dinosaur"], "Text 2 leaves the question open."),
 ("Text 1: Remote work weakens mentorship, since junior employees learn chiefly by overhearing experienced colleagues.\n\nText 2: At a firm that went remote, juniors in teams with scheduled weekly pairing received more feedback than they had in the office. Juniors in teams without it received much less.",
  "By indicating that the effect Text 1 describes depends on how remote work is organized",
  ["By rejecting the idea that junior employees benefit from mentorship", "By confirming that remote work reduced feedback in every team", "By showing that overhearing colleagues is more valuable than pairing"], "Results differ with scheduled pairing."),
 ("Text 1: The poet's repeated revisions show that she was never satisfied with her work.\n\nText 2: Her letters describe revising as the part of writing she enjoyed most, and she often returned to poems she called finished simply for the pleasure of it.",
  "By offering a different explanation for the behavior Text 1 describes",
  ["By questioning whether the poet revised her work often", "By claiming that her revisions made the poems worse", "By agreeing that dissatisfaction drove her to revise"], "Text 2 attributes revision to enjoyment."),
],
"central_ideas_details": [
 ("Visitors often assume that the garden's wild corner has been neglected. In fact it takes more labor than the formal beds: gardeners weed out aggressive grasses by hand so that fragile meadow species can persist. Its disorder is carefully maintained.",
  "The garden's seemingly untended area is actually the product of deliberate work.",
  ["The formal beds receive less attention than visitors expect them to.", "Aggressive grasses are the main threat to every part of the garden.", "Visitors prefer the wild corner to the formal beds."], "The passage corrects the impression of neglect."),
 ("When the orchestra began publishing its rehearsal disagreements, managers feared audiences would think it dysfunctional. Ticket holders instead reported listening more closely, curious to hear how each dispute had been settled. Exposure of the conflict became part of the draw.",
  "Revealing internal disputes unexpectedly deepened audiences' engagement.",
  ["Orchestras perform better when their members disagree openly.", "Managers were right to worry about the orchestra's reputation.", "Ticket holders wanted to help settle rehearsal disputes."], "The feared harm turned into interest."),
 ("A translator of the old sea ballads faces a choice. Keeping the rhyme forces changes in meaning; keeping the meaning loses the rhythm sailors once hauled ropes to. Marta Lind publishes both versions side by side, holding that neither alone is the song.",
  "Lind presents two translations because each captures something the other cannot.",
  ["Lind believes that rhyme matters more than meaning in ballads.", "Sailors used the rhythm of ballads to coordinate their work.", "Old sea ballads cannot be translated in any useful way."], "Both versions are needed."),
 ("Early seismometers recorded the quake faintly, and it was long filed as minor. Much later, a study of drowned forests and displaced shorelines showed that the ground had dropped by meters. The instruments, tuned to rapid shaking, had largely missed a slow rupture.",
  "Physical evidence revealed that a quake had been underrated because of the instruments' limits.",
  ["Drowned forests are more reliable than any seismometer.", "Early seismometers were tuned to detect rapid shaking.", "The quake caused more damage than any other of its era."], "The whole text is about a revised estimate and why it was needed."),
],
"command_of_evidence": [
 ("Claim: The finches' longer beaks spread because of backyard feeders, not because of a change in wild food sources.",
  "Beak length rose only in areas with feeders, including areas where wild food had not changed.",
  ["Finches with longer beaks were seen at feeders in several towns.", "Beak length rose in areas where both feeders and wild food had changed.", "Feeder sales and average beak length both rose over the same decades."], "It separates the two possible causes."),
 ("Claim: Background music hurts reading comprehension because its lyrics compete for language processing, not merely because it is noise.",
  "Comprehension fell with sung music but not with the same music played without vocals at equal volume.",
  ["Comprehension was lower with sung music than in complete silence.", "Comprehension fell equally with sung music and with traffic noise at the same volume.", "Most participants said lyrics distracted them more than instruments did."], "Only the lyrics differ between the conditions."),
 ("Claim: Ancient potters at the site imported their clay instead of digging it nearby.",
  "The pots contain a mineral found in distant riverbeds but absent from all local deposits.",
  ["The pots resemble the style of pots made in a distant region.", "Local clay deposits show few signs of ancient digging.", "The site lay along a route used by traders."], "Composition ties the clay to a distant source."),
 ("Claim: A later lunch period, rather than a longer one, improves students' afternoon attention.",
  "Attention improved when lunch moved later without changing length, but not when it was lengthened at the old time.",
  ["Attention improved when lunch was made both later and longer.", "Students with later lunches reported feeling less hungry in the afternoon.", "Schools with longer lunches had attention scores like those of other schools."], "Timing and length are varied separately."),
],
"inferences": [
 ("A beetle species was thought to find mates by scent. Yet males whose antennae, their only scent organs, were covered still located females as quickly as other males did, though only in daylight; in darkness they failed. This suggests that ______",
  "the beetles can rely on vision to find mates when scent is unavailable.",
  ["scent plays no role in how the beetles find mates.", "females release scent only during the day.", "covering the antennae also impaired the males' vision."], "Success without scent depends on light."),
 ("A language app's long-time users score higher on fluency tests than new users. But most people who start the app quit within a month, and those who quit tend to be those who found the lessons hardest. The higher scores therefore ______",
  "may partly reflect who keeps using the app rather than what the app teaches.",
  ["show that the app's lessons are too difficult for most people.", "prove that the app has no effect on users' fluency.", "indicate that new users study more than long-time users."], "Selective dropout can produce the difference."),
 ("Tree rings from the valley are narrow in dry years. A beam in the old chapel shows a long run of wide rings, then ends without its outermost layers, which the carpenter trimmed away. The year of the last surviving ring is thus ______",
  "the earliest the tree could have been cut, not necessarily when it was.",
  ["the year in which the chapel's construction was completed.", "the final wet year before a long drought began.", "later than the year in which the carpenter trimmed the beam."], "Trimmed rings mean the tree lived at least that long."),
 ("A museum found that visitors spent longer at paintings with detailed labels. However, curators had given detailed labels only to the collection's most famous works. To learn whether labels themselves hold attention, the museum should ______",
  "assign detailed labels to paintings regardless of how famous they are.",
  ["remove all labels from the collection's most famous works.", "ask visitors which of the paintings they had heard of before.", "add even longer labels to the works that already have detailed ones."], "Random assignment separates labels from fame."),
],
"transitions": [
 ("The survey's authors expected rural residents to support the clinic more strongly than city residents. ______ support was nearly identical in the two groups.",
  "As it turned out,", ["Accordingly,", "Similarly,", "For instance,"], "The result departs from the expectation."),
 ("The alloy resists corrosion far better than ordinary steel. It is, ______ much harder to weld, which limits where builders can use it.",
  "however,", ["moreover,", "therefore,", "in other words,"], "A drawback contrasts with the advantage."),
 ("Octavia Reyes did not merely collect local recipes. ______ she tested each one, noting where a cook's memory and the written version parted ways.",
  "Rather,", ["Nevertheless,", "Likewise,", "Consequently,"], "The second sentence replaces 'merely collect' with what she did."),
 ("Some desert seeds sprout only after heavy rain. A light shower cannot wash away the chemical that keeps them dormant. ______ a seedling rarely emerges without enough water to survive.",
  "Thus,", ["Still,", "Meanwhile,", "By comparison,"], "This follows from how the chemical works."),
],
}


def _harder(skill, base):
    def gen(rng, difficulty):
        if difficulty != "hard":
            return base(rng, difficulty)
        text, correct, wrongs, expl = rng.choice(RW_HARD[skill])
        choices, idx = build_choices(rng, correct, wrongs)
        return {"prompt": f"{text}\n\n{HARD_STEMS[skill]}", "choices": list(choices),
                "answer_index": idx, "explanation": expl}
    return gen


for _skill in RW_HARD:
    RW_GENERATORS[_skill] = _harder(_skill, RW_GENERATORS[_skill])


def generate(skill_id: str, rng, difficulty: str) -> dict:
    gen = RW_GENERATORS.get(skill_id)
    if gen is None:
        raise KeyError(skill_id)
    return gen(rng, difficulty)