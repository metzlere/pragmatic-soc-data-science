# Phase 03: Build - Standardize Delivery

You came out of Phase 02 with an approved use case and a justified method. Phase 03 is about turning that into something the team can actually run, review, and maintain. The goal is not to write the cleverest implementation. The goal is to make sure the next analytic looks enough like this one that anybody on the team can pick it up without a tour.

This phase is intentionally less prescriptive than the others. Every team has different tooling, different platforms, and different constraints. What matters is that you commit to a small set of standards and apply them consistently. The artifacts in this folder are the standards. The scaffold is the shape. The rest is up to you.

The output of this phase is a tested, documented analytic built to your team's standard scaffold. That deployed analytic is the input to Phase 04.

---

## Artifacts

| Artifact | Template | Example |
|----------|----------|---------|
| Analytic Design Doc | [`templates/analytic_design_doc.md`](templates/analytic_design_doc.md) | [`examples/analytic_design_doc.md`](examples/analytic_design_doc.md) |
| Analytic Profile | [`templates/analytic_profile.md`](templates/analytic_profile.md) | [`examples/analytic_profile.md`](examples/analytic_profile.md) |
| Validation Plan | [`templates/validation_plan.md`](templates/validation_plan.md) | [`examples/validation_plan.md`](examples/validation_plan.md) |
| Standard Analytic Project Structure | [`templates/standard_analytic_project_structure/`](templates/standard_analytic_project_structure/) | [`examples/standard_analytic_project_structure/`](examples/standard_analytic_project_structure/) |

The Design Doc, Profile, and Validation Plan are filled out once per analytic. The project structure is a reference scaffold that your team adapts once and then reuses for every new analytic.

---

## How to Work Through This Phase

This is roughly sequential, but Build is the phase where iteration is most expected. You will write the design doc, start building, learn something that invalidates an assumption, and update the design doc. That is normal. The artifacts are not contracts you have to honor forever. They are working documents that should reflect what the analytic actually is at any given moment.

### Step 1: Write the Analytic Design Doc

**Artifact:** `analytic_design_doc.md`

Before you write code, write down what you are about to build. This is the engineering equivalent of the use case proposal from Phase 02, except now the audience is whoever will read your code or inherit your analytic six months from now. The design doc should cover assumptions, dependencies, data flow, feature logic, output format, and potential points of failure.

The point of this document is to make decisions visible. Why did you pick a 30-day baseline window instead of 14? Why is the output keyed by host and not by user? Every one of those choices is going to come up later, and you do not want to be the only person who remembers the reasoning.

Keep it pragmatic. A design doc that nobody updates because it is too long is worse than a short one that stays accurate. If you find yourself writing pages of prose, you are probably overdoing it.

### Step 2: Build to the Standard Scaffold

**Artifact:** `standard_analytic_project_structure/`

Every analytic the team builds should fit into roughly the same shape. Where does the data loading code live. Where do the features live. Where is the configuration. Where are the tests. Where do the outputs get written. You shouldn't have to answer those questions differently for every project.

The reference scaffold in this folder is one example of what that shape can look like. It is not the only valid layout, and your team should adapt it. What it should not do is change from analytic to analytic without a good reason.

A few principles that the scaffold tries to enforce:

- **Logic is separated from configuration.** Thresholds, windows, paths, and population filters live in a config file, not hardcoded in the source. If you have to change a number, you should not have to read code to find it.
- **Inputs and outputs are explicit.** The analytic should be obvious about what data it reads, what it writes, and where. No hidden file paths buried four functions deep.
- **There is one entry point.** A single script or command that runs the analytic end to end. Not a notebook. Not a shell script that calls four notebooks.
- **Tests exist, even if they are minimal.** At least one integration test that feeds sample data through the pipeline and checks the output shape. The bar is not test coverage. The bar is "does this break loudly when something is wrong."
- **Documentation lives next to the code.** The design doc, profile, and validation plan live in the project directory, not in a separate wiki that nobody updates.

Two analytic archetypes cover most of what a SOC data science team will build, and the scaffold should support both:

- **Model-based analytics.** Anything with a trained model. Shared dataset and model abstractions, common training and inference patterns, reproducible runs. New data sources and models should plug into the same shape.
- **Query or pipeline analytics.** ETL, SQL, heuristics, or rule-derived detections that do not need a trained model. These still follow the same standards for inputs, configuration, testing, and documentation. They just skip the training step.

Notebooks are fine for exploration. They are not fine as production analytics. If a notebook is producing alerts that anybody acts on, it has earned the right to be promoted to a real project and rebuilt against the scaffold. Do not pass your teammates `dns_dbscan_final_v2.ipynb` and expect them to maintain it.

### Step 3: Validate the Analytic

**Artifact:** `validation_plan.md`

Validation in Phase 03 is about answering a narrower question than Phase 04 will ask. Phase 04 asks whether the analytic is operationally valuable. Phase 03 asks whether it actually does what you said it would do.

That means checking that the detection logic produces the outputs you expect on data you understand. Run it against historical incidents if you have them. Run it against data where you know the ground truth, even if that ground truth is just "we are pretty sure nothing weird happened in this window." Look at the outputs by hand. Tune the obvious noise.

You are not trying to prove the analytic is perfect. You are trying to prove that it is not broken in ways that would embarrass you when an analyst opens the first alert. The validation plan should make that work explicit so somebody else can repeat it later.

Tuning belongs here too. Most data-driven detections are too noisy on their first run. Adjusting thresholds, adding allowlists, filtering out known-benign populations, and refining feature definitions are all part of build, not part of operations. By the time the analytic ships, it should already have had at least one round of "look at the output and fix the obvious problems." If you skip this and let analysts find the noise for you, you will burn the trust you need for Phase 04 to work.

### Step 4: Write the Analytic Profile

**Artifact:** `analytic_profile.md`

This is the artifact that you can share within your organization. The design doc is for engineers and the validation plan is for the data science team. The profile is for everybody else. The adjacent team that wants to know what you are running, the manager who asks what data science is doing this quarter. They do not need to read your code. They need a one-page answer to a few practical questions:

- What does this detect, in plain language?
- How does it work, again in plain language, no model jargon?
- What does an alert look like when it fires?
- What is the analyst supposed to do with it?
- How reliable is it right now, and what are the known blind spots?

Write the profile last, when you actually know the answers. Writing it forces you to confirm that the analytic is something you can explain. If you cannot fit a clear description of your analytic on one page, that is information. Either the analytic is doing too much, or you do not understand it well enough to ship it.

This also helps you build a portfolio of the analytics you've built, and you can use it to brag about the impact they've made. Data Science in many organizations is a luxury, and needs to continuously justify its existence and the investment. Maintaining the analytic profiles helps you say "here is how we are using data science right now to deliver value." 

---

## A Note on Premature Engineering

There is a temptation in this phase to build infrastructure instead of analytics. To stand up a beautiful framework with abstract base classes, plugin systems, and a custom CLI before a single detection has run. Try to not do that. 

Build the first analytic the simple way. Build the second one the simple way. By the third one you will see what is actually shared and what is not, and the abstractions you write at that point will be the right ones. The abstractions you write before then will be the wrong ones, and you will have to tear them out later. Pull common code into shared modules when you have evidence that it should be shared, not when you imagine it might be.

The scaffold in this folder is meant to give you structure, not infrastructure.

---

## When Is This Phase Done?

This phase is complete when you have an analytic that is:

- Built to the team's standard scaffold, not a one-off project
- Documented with a design doc, validation plan, and profile that are all consistent with the code
- Validated against data you understand, with at least one round of tuning already applied
- Capable of being run by somebody other than the author with no special knowledge

You should be able to hand the project off to a teammate, walk them through the profile in five minutes, and have them able to run it themselves. If that is not true yet, you are not done.

The deployed analytic is the input to Phase 04, where the team starts collecting feedback and deciding whether the thing actually earns its keep.
