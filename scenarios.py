"""
What your test runs. ← UNIT 8, MILESTONE 3

Each of your five criteria needs something run against it. A criterion about
false positives needs your own writing. One about label coverage needs inputs
across the score range. One about the appeal path needs a real content_id.

Working that out is Milestone 3's first step, and this file is where you write
it down. `run_eval.py` runs everything here three times.

Two are filled in as examples. Replace them with what your criteria actually
need — these are a shape, not a set.

A scenario carries **either** of these:

    "texts"   a list of strings. Each is sent as {"text": ..., "creator_id": ...}
              with a creator_id made up for you. Use this for most criteria.

    "bodies"  a list of whole request bodies, sent exactly as written. Use this
              when the malformed request IS the point — empty text, no `text`
              field at all, something enormous. A bad-input criterion needs it,
              because you cannot express "the field is missing" as a string.
"""

SCENARIOS = [
    {
        "name": "AI label accuracy",
        "criterion": 1,
        # ⚠️ PUT YOUR OWN WRITING HERE. Not AI text, not a sample from the web —
        # things you actually wrote. This is the criterion that matters most and
        # it's meaningless with someone else's prose.
        "texts": [
            "In today’s fast-paced digital landscape, leveraging cutting-edge artificial intelligence is not merely an option—it is an absolute necessity. Furthermore, by delving into the intricate tapestry of data-driven insights, organizations can seamlessly optimize their workflows, foster cross-functional synergy, and unlock unprecedented operational efficiency. Ultimately, embracing this transformative paradigm shift empowers visionary leaders to navigate complex challenges and elevate their strategic outcomes to new heights.",
            "Navigating the multifaceted realm of modern sustainability requires a holistic, forward-thinking approach—one that balances ecological stewardship with long-term economic viability. Moreover, by cultivating resilient supply chains and championing innovative green technologies, forward-looking enterprises can mitigate environmental risks while simultaneously driving meaningful stakeholder value. In conclusion, this pivotal commitment to responsible growth serves as a beacon of progress in an ever-evolving global marketplace.",
            "The rapid proliferation of remote work environments has fundamentally reshaped the traditional corporate ecosystem—ushering in a dynamic new era of digital collaboration. Additionally, by harnessing robust cloud-based infrastructures and prioritizing seamless communication, distributed teams can transcend geographical boundaries, bolster employee engagement, and cultivate a thriving culture of continuous innovation. Indeed, mastering these essential pillars remains paramount for sustaining competitive advantage in the modern workplace.",
            "Embarking on the transformative journey of personal finance management can often feel like traversing an intricate labyrinth—filled with nuanced decisions and pivotal milestones. However, by systematically diversifying investment portfolios, mitigating unnecessary expenditures, and fostering disciplined saving habits, individuals can effectively safeguard their financial futures and achieve enduring peace of mind. Consequently, adopting these foundational principles lays the groundwork for sustainable wealth creation and long-term prosperity.",
            "Within the vibrant tapestry of culinary arts, mastering the delicate interplay of contrasting flavors stands as a testament to true gastronomic excellence—bridging timeless tradition with bold, contemporary creativity. Specifically, by meticulously harmonizing rich, savory undertones with bright, acidic accents, discerning chefs can elevate humble ingredients into unforgettable sensory experiences. Thus, this unwavering dedication to culinary craftsmanship continues to captivate palates and redefine the boundaries of modern dining."
        ],
    },
    {
        "name": "Human label accuracy",
        "criterion": 2,
        # Inputs spread across your score range, so you can check all three
        # labels are actually reachable.
        "texts": [
            "The fog came on the shore, inching in the distance like a white mist. All around was grey clouds spreading or approaching the town as minutes went by. The villagers felt the mist sweep over them coldly until the mist was so dense that nobody could see even the toes of their feet.",
            "What I should do when I grow up. Should I listen to my parents. Should I chase my dreams. What is the best choice? I don't want anyone to get mad, I thought it was okay. I guess now I have to deal with the aftermath.",
            "I used to wait afterschool everyday for my parents to pick me up. Despite my mom not having work she would be late some times because they're tired or haven't really slept. Those days we never knew how to use the bus because our beliefs on public transportation was danger. Later though we learned it is very important for being a independent person. It would've been a great help to know how to take the bus and understand how important transporation was at a young age. Knowing the importance of transporation earlier even if walking home or going home as a kid would be scary at first is extremely important in developing a social life and growing up in general. Now I don't even drive even with a driver's license and still rely on my parents as a 20 year old.",
            "It's difficult to choose what to eat today. I usually eat rice but one of my favorite foods is ramen noodles. Its really tasty and part of why I like it is because of a show I watched when I was little called Naruto.",
            "Let's be clear, the answer is right in front of you and once you see it you cant unsee it. Honestly, don't focus on the minor details, you'll miss the bigger picture."
        ],
    },
    {
        "name": "Endpoints guards",
        "criterion": 3,
        "bodies": [
            {"text": "", "creator_id": "eval_bad_empty"},
            {"text": None, "creator_id": "eval_bad_null"},
            {"text": [], "creator_id": "eval_bad_list"},
            {"text": {}, "creator_id": "eval_bad_dict"},
            {"creator_id": "eval_bad_missing"},
            {"text": "word" * 3000, "creator_id": "eval_bad_huge"},
        ]
    },
    {
        "name": "Uncertain score spread",
        "criterion": 4,
        "texts": [
            "Current storage utilization across the primary production database cluster has reached 78% of provisioned capacity, representing a 14% increase over the prior quarter. At the current ingestion rate of 45 GB per day, the existing volume will reach critical thresholds within approximately 11 weeks. Storage auto-scaling has been enabled as a short-term safeguard, and a schema archival migration is scheduled for the upcoming maintenance window to purge records older than 24 months.",
            "This release resolves a race condition in the background worker service that occasionally caused duplicate webhook deliveries during high-concurrency bursts. Rate-limiting headers (X-RateLimit-Remaining and X-RateLimit-Reset) are now standardized across all public v2 endpoints. Deprecated legacy authentication parameters have been removed; integrations must pass bearer tokens exclusively via the Authorization header.",
            "Effective November 1, all third-party packages introduced into production repositories must pass automated license compliance and vulnerability scans prior to pull request approval. Dependencies with unresolved critical CVEs or restrictive copyleft licenses will automatically block the CI build pipeline. Exceptions require documented security review sign-off from the platform engineering lead.",
            "Backend API integration for the billing module concluded on schedule, with unit and integration test coverage currently sitting at 89%. Frontend checkout state management is undergoing final QA verification following two minor layout fixes on mobile viewports. Load testing against the staging environment is slated to begin Wednesday at 10:00 UTC to validate baseline throughput targets.",
            "In the event of an unresponsive primary node, verify replication lag across available read replicas prior to initiating promotion. Execute the failover script from the bastion host and confirm that DNS CNAME records propagate to the newly promoted primary endpoint within 60 seconds. Once traffic stabilizes, place the former primary node into maintenance mode for diagnostic log collection before rejoining it to the cluster."
        ]
    },
    {
        "name": "Appeal to wrong score",
        "criterion": 5,
        "bodies": [
            {"content_id":"c_f24fc8e9b21b", 
             "creator_id": "eval_appeal_1",
             "text":"I wrote the entire report myself based on my own troubleshooting work, as shown by the specific details in the opening sentences. I only used a built-in grammar and tone-polishing tool at the end to help me wrap up the conclusion so it sounded more professional for management."},
            {"content_id":"c_9e8432843dc8", 
             "creator_id": "eval_appeal_2",
             "text": "The specific actions I described—printing a sheet, taping it to the fridge, and moving cleaning supplies—are real physical tasks I personally completed at work. I only tried to write a formal opening sentence to make my quick update look like an official memo, which caused an awkward shift in tone."},
            {"content_id":"c_c2e1a04a2a25", 
             "creator_id": "eval_appeal_3",
             "text": "I wrote these ideas myself for an education class, but I used a thesaurus and formal academic phrasing to avoid repeating simple words and to meet my professor's strict formal tone requirements. Over-relying on formal vocabulary made my writing stiff, not AI-generated."},
            {"content_id":"c_9dc2636d158e",
             "creator_id": "eval_appeal_4",
             "text":"All of the actual meeting topics, decisions, and updates came directly from my own notes taken during our neighborhood meeting. Because my rough bullet points were fragmented, I used a basic auto-complete and phrasing tool to turn them into complete sentences for the newsletter."},
            {"content_id":"c_5fff7031c2c2", 
             "creator_id": "eval_appeal_5",
             "text":"As a non-native English speaker applying for a professional job, I relied heavily on standard cover letter templates and a grammar-checking tool to make sure my application didn't have awkward phrasing or errors. The elevated vocabulary reflects standard business templates I studied rather than AI generation."}
        ]
    }
    # A bad-input criterion looks like this. Uncomment and adjust if that's one
    # of your five — these are raw request bodies, sent exactly as written.
    #
    # {
    #     "name": "bad input",
    #     "criterion": 3,
    #     "bodies": [
    #         {"text": "", "creator_id": "eval_bad_empty"},
    #         {"creator_id": "eval_bad_missing"},          # no text field at all
    #         {"text": "word " * 50000, "creator_id": "eval_bad_huge"},
    #         {"text": None, "creator_id": "eval_bad_null"},
    #     ],
    # },

    # TODO: add what your remaining criteria need.
    #
    # A criterion about the appeal path can't be tested by sending text alone;
    # it needs a submission first and then an appeal against the content_id
    # that came back. You'll need to test that one by hand, or extend this file
    # and run_eval.py to do it. Saying which you did is part of the write-up.
]


def validate() -> list[str]:
    """
    Complain about anything malformed, before a long run rather than during.

    A "bodies" scenario is deliberately exempt from the empty check — an empty
    string is the whole point of a bad-input case, and refusing to run one
    would make that criterion untestable.
    """
    problems = []
    for i, scenario in enumerate(SCENARIOS, 1):
        if not scenario.get("name"):
            problems.append(f"scenario {i} has no name")

        texts = scenario.get("texts")
        bodies = scenario.get("bodies")

        if texts and bodies:
            problems.append(
                f"scenario {i} ('{scenario.get('name')}') has both texts and "
                f"bodies — pick one"
            )
            continue

        if bodies:
            for j, body in enumerate(bodies, 1):
                if not isinstance(body, dict):
                    problems.append(
                        f"scenario {i}, body {j} is not a dict — bodies are whole "
                        f"request bodies, like {{'text': '', 'creator_id': 'x'}}"
                    )
            continue

        if not texts:
            problems.append(f"scenario {i} has no texts and no bodies")
            continue

        for j, text in enumerate(texts, 1):
            if not str(text).strip():
                problems.append(
                    f"scenario {i}, text {j} is empty — if an empty submission is what "
                    f"you're testing, use 'bodies' instead of 'texts'"
                )
            elif str(text).startswith("REPLACE ME"):
                problems.append(
                    f"scenario {i} ('{scenario.get('name')}'), text {j} is still "
                    f"the placeholder"
                )
    return problems
