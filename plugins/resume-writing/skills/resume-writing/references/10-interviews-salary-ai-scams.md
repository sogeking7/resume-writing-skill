# Interviews, salary, AI tools, scams and other topics

This file covers side topics of the channel: using AI tools to write a resume, showing AI experience on a resume, applicant tracking systems, paid services and scams, languages, plain wording, interviews, and salary.
Read it when the person asks about one of these topics, and read part 1 before you write or rewrite any resume text.
Source: chapter 10-interviews-salary-ai-scams-other of the notes library (a copy is in `full/10-interviews-salary-ai-scams-other.md`). It reflects his position as of December 2026 unless a line says otherwise.
Examples in this file were written for this guide to illustrate his rules. They are not quotations.

How to read the labels:

- `[R3]` is the number of the rule in the source chapter. `[2 Salary and market]` or `[4]` means that section of the chapter.
- "Support" says roughly how many notes back the rule, and the dates of the first and last one. The counts are rough. Several notes can come from one video.
- Points with about five notes or fewer are under "Said once or rarely". Do not present them as his main rules.

## Contents

- 1. Using AI tools to write the resume
- 2. Showing AI experience on the resume
- 3. Applicant tracking systems (ATS) and AI screening
- 4. Bad advice, paid services and scams
- 5. How far his advice applies
- 6. What belongs on the resume and what belongs in the interview
- 7. Spoken languages
- 8. Interviews
- 9. Salary
- 10. Job search points
- 11. Only for special readers
- Checklist

## 1. Using AI tools to write the resume

You are an AI tool, so his objections in this part apply to you.

- **Do not have an AI tool create, rewrite, fix or review the resume, and avoid AI resume builders.** `[R3]`
  - Support: about 28 notes, May 2025 to December 2026.
  - Why: Being detected is not the problem. He says recruiters cannot tell an AI resume from a badly written human one, and both fail. The problem is the content. AI guesses, adds filler, invents facts and keywords, and removes the context, the details and the reason for the work. It does not know what recruiters look for. He does not care who wrote the text, only whether it is relevant to the job.
  - Most recent (December 2026): Even when his own advice is put through an AI tool, the bullets come out close to right but slightly wrong, and they do not work.
  - Exceptions: He accepted AI-written cover letters (June 2025), because he does not read them. He says one or two AI tools can help with the job search, but not with creating the resume.
  - Earlier: In May and June 2025 he accepted AI for formatting, while calling it very bad at bullets. In 2026 he says not to put the resume through AI at all. He has not spoken about formatting alone again.
  - Earlier: In September 2025 he did not mind text that sounds like AI if it showed how the work was done.
- **If the person used AI anyway, remove the prompt and the tool's opening reply from the document.** `[R3]`
- **Look for the signs that make text read like AI output.** `[R3]` He names three: broad bullets with no specifics, vague business phrases, and a repeated pattern of a keyword, then a parenthesis, then a description. A human may have written such text. It fails either way.
  - Wrong: "Drove cross-team alignment to deliver innovative digital solutions."
  - Right: "Built the online booking page with React.js, TypeScript, Node.js, MySQL for a regional ferry company, so that passengers could buy tickets at home instead of queuing at the port."
  - What changed: the tools, the thing that was built and the reason are now stated. The first version could describe any job.

**What this means for you.** These steps are this guide's way of answering his objections. They are not his approval of AI help.

1. If the person asks what he thinks of AI-written resumes, or asks whether to use you for this, tell them his position plainly, including the December 2026 remark.
2. Use only facts the person gave you. If a tool, a task or the reason for the work is missing, ask. Do not guess, and do not add a keyword the person has not confirmed.
3. Keep the person's specific details. Do not smooth them into general phrases.
4. Ask the person to check that every line is true and that they can explain it in an interview.

## 2. Showing AI experience on the resume

- **Show a little AI experience, and do not fill the resume with it.** `[R4]` Use a line or two that names one or two tools, probably in the second bullet of a job. Do not put AI in every bullet. Show the basic tools of the role first.
  - Support: about 27 notes, December 2024 to December 2026. The latest general statement is from September 2026.
  - Why: Employers want to know that you can use the tools. But most companies, including startups built around AI, want a solid engineer first. Resumes with too much AI are often declined.
  - Limit: He gives no exact maximum beyond "a line or two" and "one or two tools".
  - Earlier: In February 2025 he said that, for a general software internship, AI helped only for AI roles. In November 2025 he called it a growing bonus for almost every role. In July 2026 he said to show it, even if you only use the tools.
- **Set the amount of AI by role.** `[R4, 4]`

| Role | How much AI to show | Date of the statement |
|---|---|---|
| Software engineer, full stack developer | A small addition only. A resume full of AI is a bad sign. | March and August 2026 |
| Data scientist | Some, but only a little | March 2026 |
| Data roles in general | A moderate amount | March 2025 |
| Data analyst | Show that you use AI tools, not that you build them | December 2026 |
| Embedded engineer (software inside devices) | Often wanted, not required | October 2026 |
| Software intern | A little | September 2026 |
| AI intern | Much more than a software intern | September 2026 |
| AI-centred roles, including "AI engineer" | Still only a little. Show a solid software engineer first. | February, April and October 2026 |

- **When AI work is relevant, name the kind of AI, name the tool, and say what it did.** `[R8]` "AI tools", "LLM" (large language model) or "agentic" alone says nothing. State the kind, such as LLM or NLP (natural language processing). State the tool: LangChain for ordinary agents, LangGraph for roles with several agents. Say whether you built single agents or a system of several agents. Also write the plain word "AI".
  - Support: about 18 notes, January 2025 to December 2026.
  - Why: There are thousands of tools. In March 2026 he said that work with several agents was what employers wanted. A reader may not know that "agentic", or a product such as GitHub Copilot, means AI.
  - AI developer roles: Employers want you to build agents, not to use AI coding agents. Put agent workflows and agent development kits above chatbots, which are not viewed well. In October 2026 he still advised LangChain and LangGraph for these roles.
  - Machine learning roles: In May 2026 he said hiring there is moving away from agent work, so a resume with LangChain or LangGraph may be passed over.
  - Example for a software engineer who uses an AI tool:
    - Wrong: "Used AI tools to improve development."
    - Right: "Wrote automated tests with Java, JUnit, Mockito, the AI coding tool GitHub Copilot, which drafted the first version of each test, so that a regional bank could update its loan website without customers losing their applications."
    - What changed: the tool is named, called AI, and given a clear task. The basic tools of the role come first.
  - Example for an AI developer:
    - Wrong: "Worked on agentic solutions."
    - Right: "Built a multi-agent AI system with Python, LangGraph, large language models (LLM), PostgreSQL, in which one agent read each insurance claim and a second agent checked it against the policy, so that claims staff no longer had to search long documents by hand."
    - What changed: the kind of AI, the tools, the number of agents and the reason are all stated.

### Said once or rarely

- **Do not believe that a resume needs performance numbers. One AI number is worth adding for a software engineer.** `[R28]` That number is a large count of (weekly) users of AI or multi-agent infrastructure you built, which many engineers use to create and run agents. About 4 notes in this chapter, October 2025 to October 2026.
  - Why: He has recruited since 2015 and says that people who demand metrics are lying or misinformed. He claims that this one AI number brings interviews at almost every startup.
  - Earlier: In October 2025 he rejected metrics with no exception. The AI exception appears in September and October 2026.
  - Example: "Built the AI agent platform with Python, LangGraph, Kubernetes, PostgreSQL that 900 engineers used every week to create and run their own agents, so that each team did not have to build the same tools again."
  - Why it fits: the only number is the count of people who used the thing that was built.
- Do not list a project that claims to score resumes like an ATS or to reject applicants by a keyword threshold. He says these systems do not work that way, and that it could be illegal (May and June 2026). `[2 Job search and scams]`

## 3. Applicant tracking systems (ATS) and AI screening

- **Do not write the resume to beat software. A person rejects it.** `[R5]` An ATS is the system where a company stores applications, such as Workday, ADP or Taleo. He describes it as a filing cabinet that shows applications in the order they arrived. It does not scan, score, rank or reject. There is no keyword filter to pass, and the scores from online resume scanners mean nothing.
  - Support: about 25 notes, October 2024 to December 2026.
  - Why: AI features cost money and need setup, and recruiters who tried them turned them off or do not use them. The rare systems with AI only mark a possible match, and a person must still reject by hand. He says automatic rejection could get a company sued for discrimination.
  - Exception: AI companies probably do scan (September 2025).
  - How rare he says AI screening is: about 1 in 100 applications (May 2025), 1 to 2 in 100 (September 2025), 98 to 99% of cases without it (October 2025), and "exists, but too few to matter" (May 2026). In December 2026 he added that AI matching with no human review can be illegal. These are his estimates and his view of the law.
- **Do not add hidden white text that gives instructions to an AI scanner.** `[R5]` He says it will not work, except perhaps at an AI company (October 2025).
- **If the person cites a study that proves AI rejection, give his answer to the one he discussed.** `[R5]` In June 2026 he said that the study covers one rarely used platform (pymetrics) and 1,746 positions, so it does not represent hiring in general.

### Said once or rarely

- Repeating keywords many times does not get you a job (August 2026). `[2 Job search and scams]`

## 4. Bad advice, paid services and scams

- **Do not trust resume advice from paid resume writers, career coaches, school career centers or friends.** `[R6]` He adds engineers at large technology companies, working professionals, colleagues, most human resources staff and career forums. He calls many career coaches scams. In his view only recruiters know what works.
  - Support: about 22 notes, November 2024 to December 2026.
  - Why: The job market changed, and the old advice worked only when the market was fair or good. Paid writers can please the customer and still fail with recruiters. Friends write for themselves, not for the hiring team. The typical engineer's own resume is poor. He once put college advice at about 20 years out of date.
  - Exception: University contacts are useful. Just do not take their resume advice (October 2026).
  - Advice he names as bad: decorated wording, corporate language, special designs, "differentiate yourself", dense technical bullets, and "you need metrics".
  - If the person already paid and the resume fails: he suggested asking for a refund or a chargeback (the bank reverses the card payment) for a $200 resume he judged a scam. He also suggested trying for a refund on a paid resume that brought 1 interview in 150 applications.
- **Do not pay for an "ATS-compliant" resume, for LinkedIn optimization or for LinkedIn banners.** `[R27]` He says people who sell ways to beat an ATS are scamming, lying or uninformed. Also distrust anyone who says to optimize for an ATS and does not tell you to apply early.
  - Support: about 11 notes, May 2025 to October 2026. They overlap with part 3.
  - Why: What you need to know is simple and costs nothing. More scammers sell resume advice when the economy is weak.
  - LinkedIn Premium: candidates should not pay for it. He says it helps recruiters only.

### Said once or rarely

- `[2 Job search and scams]`
  - Craigslist is worth checking, above all for entry-level work. Most posts are scams, but about 5% are real, from small firms (maybe under 50 staff) that post nowhere else. Be careful (February and June 2026).
  - Postings for a work-from-home admin coordinator can be check scams (January 2025).
  - Do not spend time on AI tools that send mass applications. One candidate who used such a tool got nothing (May 2026).
  - Websites that match candidates to jobs like a recruiter are bad (September 2026).
- `[2 Interviews and process]` Ignore advice on how to go around recruiters. At a company with more than 50 people you will deal with one anyway, even if you do not notice (July 2026).

## 5. How far his advice applies

- **Treat his advice as general advice from a United States (US) recruiter with mostly corporate experience.** `[R14]` Every rule has exceptions. If the person's resume already brings 1 interview in 5 or 1 in 10 applications, he says to ignore his advice.
  - Support: about 13 notes, February 2025 to September 2026.
  - Why: Hiring depends on location, level, type of job, time of year and more.
  - Exception: Government resumes are different (July 2026).
  - Outside the US, most recent (September 2026): It works in many countries but not in the Netherlands, and it is about 90% effective outside the US. Countries and regions he named that month: US, United Kingdom, Canada, Mexico, Africa, European Union countries such as Germany, Turkey, Australia and India.
  - Earlier: He judged only for the US (February 2025). He then said it had worked in several regions, with India unknown (September 2025). He said he did not know the Dutch market (December 2025), and that the advice works less well abroad (February 2026).

### Said once or rarely

- He says his method, which goes against common advice, got people a 67% salary increase (August 2026). This is his claim. He gives no number of people and no period, so do not promise it. `[2 Salary and market, 5]`

## 6. What belongs on the resume and what belongs in the interview

- **Do not try to stand out, impress or boast on the resume. Show the minimum qualifications there, and stand out in the interview.** `[R1]` The only job of a resume is to get an interview. It should be basic, short and clear, like a form. About 75% of the role's standard qualifications are needed. Keep talent, impressive figures, advanced work and technical depth for the interview.
  - Support: about 35 notes, October 2024 to December 2026. This is the best-supported rule in this file.
  - Why: A resume is a poor way to show how good someone is. If the minimum is missing, the recruiter cannot move you forward. A resume that looks very impressive makes him suspect a fake candidate. In an interview, people can ask what a figure means.
  - Exceptions: Sales roles and director level may boast a little, in a specific way (July 2025). Corporate language might be acceptable for top executives (December 2024).
  - Example:
    - Wrong: "Redesigned a lock-free queue and cut tail latency by 43%, outperforming every previous design."
    - Right: "Built the order service with Go, Kafka, PostgreSQL, Docker for a grocery-delivery app, so that customers could see which items were in stock before they paid."
    - What changed: the first version tries to impress and only an expert can follow it. The second shows basic qualifications and a reason anyone can understand. The queue design is a good story for the interview.
- **Write for a reader who does not know your terms, and spell out acronyms.** `[R10]` If you think the reader should know something, assume they do not. Avoid titles with more than one meaning, such as "PM" or "senior manager".
  - Support: about 14 notes, October 2024 to October 2026.
  - Why: Readers have too much work and may not know the industry. The same term can mean different things in different industries.
  - Exception: AWS (Amazon Web Services) may stay as an acronym (January 2026).
  - Test (May 2025): Give the resume and your keyword list to someone who knows nothing about computers. If they cannot find the terms in 15 seconds, rewrite it.
  - Example:
    - Wrong: "Handled AP and close for all BUs."
    - Right: "Processed accounts payable, vendor invoices, bank reconciliations, month-end close in QuickBooks for a chain of dental clinics, so that suppliers were paid on time and the owners could see how much cash the business had left each month."
    - What changed: the acronyms are written out, and the reason is clear to a reader outside accounting.
- **Remove "leveraged", corporate language and praise of yourself.** `[R11]` Write used, built, created, led or developed. Write "used", not "utilized". Remove claims such as hardworking, eager to learn, or happy under challenge.
  - Support: about 12 notes, November 2024 to February 2026.
  - Why: He says "leveraging" means nothing, is rarely used correctly, and is a sign of a weak resume. The more corporate the text sounds, the lower the chance of being hired.
  - Limits: Part of this is his personal dislike. "Utilized" alone does not cause a rejection. Using the same action verb again has no real penalty (May 2025).
  - Example:
    - Wrong: "Hardworking administrator who leveraged Excel to optimize logistics synergies."
    - Right: "Used Microsoft Excel, Outlook, SharePoint to keep the delivery schedule for a furniture warehouse, so that drivers knew each morning which orders to load and customers were not left waiting."
    - What changed: the praise and the corporate words are gone, and the work and its purpose are stated.
- **Have someone check the spelling before you send the resume widely, but do not panic over one mistake.** `[R15]` One or two errors are usually accepted. Spell technology names correctly, for example React.js.
  - Support: about 9 notes, December 2024 to November 2026.
  - Why: He is dyslexic and has hired people whose resumes had errors, but many readers are strict.
  - Exceptions: An error can end the application at once for admin assistants, for jobs about correct language, and when the posting asks for accuracy. In January 2026 he added that this is probably true for software engineering. Check grammar twice for English-speaking places.
  - Earlier: In 2024 and 2025 he gave the general view, that it is usually not serious, with no exception for software engineers.

### Said once or rarely

These points are grouped by subject. Other reference files may cover the same subject in more depth.

**Jobs, titles and dates**

- **Do not present yourself as founder or owner of your own company.** `[R16]` Avoid founder, owner, co-founder and CTO (chief technology officer). Use a company name, preferably not your own name, and the title of the work you did. You can mention ownership in the interview. About 5 notes, December 2024 to December 2025.
  - Why: Managers reject it. He called it probably the second biggest warning sign.
  - Exceptions: Graphic designers and artists. Some startups like founders (10 December 2025). Showing a lot of success also excuses it. His latest answer (22 December 2025) was about changed startup titles, so its scope is uncertain.
  - Earlier: "Never", with no startup exception (December 2024 and July 2025).
  - Wrong: "Founder and CTO, Daniel Okoro Software"
  - Right: "*Software Developer, Brightpath Apps, Denver, CO*", with "*03/2023 to Current*" on the right
  - What changed: the line shows the job a recruiter is trying to fill, not the ownership.
- **Give month and year for jobs and internships, and avoid confusing overlaps.** `[R20]` About 5 notes in this chapter, April to September 2025. Why: A year alone can mean two months or a full year. Readers assume the shortest time, think you are hiding something, and probably reject. Projects do not need months (September 2025). Earlier: In May 2025 he asked for months on projects too.
- **Keep military service on the resume.** `[R24]` Keep it even if it has no keywords, but cut it to one bullet unless it is directly relevant. 3 notes, April to December 2025. The one-bullet limit is from December 2025. Why: It shows that you stay with things and follow orders, and some companies favor veterans.
- `[2 Resume content]`
  - Say what you do, not what your company does (May 2025).
  - Say which industry you worked in. If you are changing industry, keep a second version without it (October 2025).
  - Write the resume the same way in any industry (November 2026). This is about the method. It does not cancel the point above.
  - Work under a non-disclosure agreement: write it normally, without the confidential details (October 2025). Confidential clients: describe the work too broadly to identify them, but give the industry and why it mattered (February 2026).
  - Success in customer service in another industry is a transferable skill (June 2025).
  - Do not name your supervisors (March 2026).
- `[2 Interviews and process]`
  - Use the right word. "Fired" means you did something wrong. "Laid off" means it was not your fault (May and August 2025).
  - Some managers see contract work as a warning sign, and moving from contract to full-time is hard. He disagrees with those managers (August 2025).

**Education and achievements**

- `[2 Resume content]`
  - Never claim a degree you do not have, and never write anything untrue about one. Write that you graduate in May, for example. Companies check, above all in security, and you risk rejection and a permanent ban (February 2026).
  - Leave off a religious degree unless you apply to a religious organization. It may hurt (December 2024).
  - Keep patents. Give the number of patents and a link near the top, not the full list (January 2025 and May 2026).
  - Name your fraternity chapter, because a reviewer may belong to it (July 2025).
  - Professional groups can help through a shared college, event or group (June 2025).
  - Eagle Scout (the highest Boy Scout rank) is acceptable, after experience or bootcamp (July 2025).
  - Achievements outside technology, such as a black belt, can suggest social skills. A gaming rank matters less and goes lower (June 2026).
  - Put extracurricular activities near the bottom or in projects, and explain them (June 2026).
  - List volunteer work only if it shows experience that appears nowhere else. It ranks only just above projects (May 2026).

**Other sections**

- **Hobbies and interests may go at the very bottom.** `[R17]` Keep the section short and in good taste. About 5 notes, January 2025 to October 2026. Why: On a second look, a shared hobby can start a conversation with the manager. Earlier: He called it acceptable but controversial in January 2025. Since June 2026 he calls it a good idea.
  - Example: "Trail running, chess, woodworking"
- **Leave references off unless they are required.** `[R21]` Do not list them, and do not write that they are available. Keep a list ready and send it if asked. About 4 notes, February 2025 to May 2026.
- `[2 Resume content]`
  - Check that the contact details are present and correct. He called this the first rule of resumes (August 2025).
  - Make the resume specific to one job title. He loosely ranked this second or third (January 2026).
  - State the target role and main programming language on the resume, because the keywords depend on them (November 2024). He says recruiters call these "qualifications", not keywords, and that you should focus on the standard ones for the role (August 2025).
  - Content matters more than formatting. Bad formatting with good bullets beats the opposite (April 2025).
  - If you copy a resume that worked, copy its keywords and its clear wording, not its bad formatting (November 2026).
  - Scientific resumes: write for someone outside your field, and keep the depth for the interview (August 2025).
  - Driver's licence: leave it off for engineering, and in general in the US. Add it if the job needs driving (January 2025 and February 2026).
  - A front-end developer should have a portfolio. The hiring manager will open it, even though most recruiters do not (July 2026).
  - Studies show prejudice based on names. You may use a nickname (August 2025).
  - Remove a "last updated" note (February 2025).
  - The title of the resume does not matter if it is suitable for work (August 2025).
  - Keep the old version when you edit a resume that already works (February 2025).
  - Update the resume every 3 months, even when you are not looking (October 2026).

## 7. Spoken languages

- **If you speak more than one language, say so near the top, as a statement of how well you speak each one.** `[R2]` Put it with the contact details, the citizenship or the city. Do not list bare language names, and do not use bold.
  - Support: about 31 notes, March 2025 to December 2026.
  - Why: Employers find it very hard to search for people who speak several languages, partly because few candidates write it. It does not matter for about 90% of jobs, but where it is needed it can move you to the front at once. He says a company that needs the language may accept about a 20% match instead of 75%. He would call a candidate with the right language even at 2% of the qualifications. In one case managers lowered the required experience from 5 years to 2.
  - Applies to: everyone with more than one language, above all blue-collar (manual and trade) roles, and roles that need a language. For example, some roles in Canada need French and English.
  - Outside the US: a bullet that shows your level in several languages is also good (October 2026).
  - Placement: He has given several places, all near the top: below the contact details (April 2025), under education (April 2025), the very top (June 2025), under the citizenship and city line (July 2025), and near citizenship and location (March 2026).
  - Earlier: In March 2025 he said to put languages at the top when the job asks for them.
  - Example:
    - Wrong: "Languages: Spanish, English"
    - Right: "US Citizen in Tampa, FL, fluent in Spanish and English"
    - What changed: the reader sees the level, not only the names, and sees it in the header.
- **How good the language must be is not settled.** `[R2, 3]` In May 2025 he said not beginner level. In December 2025 he said even 20 to 40% proficiency is worth listing. In March 2026 he said that B1 (the lower intermediate level on the European scale) is probably not enough, but he was not sure. Later notes speak only of being fluent. Give the person these readings, and state the true level in words.

### Said once or rarely

- Having lived in or visited a country is not relevant. Speaking its language is (January 2026). `[2 Resume content]`

## 8. Interviews

- **Count a final interview as a success, and aim for many of them.** `[R13]` Failing interviews is normal. Get enough of them that you can afford to fail some.
  - Support: about 10 notes, March 2025 to March 2026.
  - Why: If you reached the final round, you did everything right. The last choice is mostly luck, for example a rival with 3 more months in one technology.
- **Show in the interview what the resume left out.** `[R1]` He names how you worked with teammates, how you talked to your manager, how you solved problems, and how you would solve a problem you do not yet know how to solve (October 2024). Expect detailed technical questions there (October 2025).
  - One November 2025 remark puts the size of a user base in the phone call. Later videos accept the number of users of something you built in a bullet (see `05-bullets.md`), so treat that remark as the earlier position.
- **Whether to boast in the interview is not settled.** `[R1, 3]` He said to do it there (July 2025 and April 2026). He then said never to do it, because managers see a person who shows off (September 2026). He then said to keep it for the technical interview (October 2026). In December 2026 he said in general terms to impress in the interview. A reading that fits the latest notes: show your best work in the technical interview.

### Said once or rarely

- **Never speak badly of a former employer or teammate.** `[R22]` When asked why you are looking, do not insult the company, and suggest that you will stay in the new job. You may say that you dislike the industry or the work culture. If the job was not what you were promised, say honestly that the role was described differently and call it a small misunderstanding. 3 notes, March 2025 to February 2026. Why: Insults probably mean immediate rejection.
  - Wrong: "My manager was terrible and they lied to me."
  - Right: "The role was described as development, but the work was mostly support. It was a small misunderstanding. I want a development role where I can stay for a long time."
  - What changed: the facts are the same, there is no insult, and the answer shows an intention to stay.
- **Use the stage where you fail to find the cause.** `[R18]` If you often fail the recruiter's first call, the resume may overstate your skills, or you may describe them poorly. If you are dropped or ignored later, the resume is mostly not the cause. After a first call, the manager may also reject the experience on the resume, not your answers. About 4 notes, March to September 2025. Part of this is his guess.
- **Expect about 11 to 15 interviews for one offer.** `[R23]` This is the latest figure (11 September 2026). 3 notes, August to September 2026. Earlier: about 13 (August 2026) and 7 to 15, with different companies (9 September 2026). In the US, keep sending about 50 applications a week even if you get 1 interview in 7. That aims at a job in about a month to a month and a half. Why keep going: an offer can still be withdrawn. Do not confuse these figures with applications per interview.
- **Show that you can explain technical things to people who are not technical.** `[R19]` About 4 notes, December 2024 to June 2026. Why: Managers and the people who control budgets are often not technical, and a company can lose clients over it. He calls it critical in roles with a lot of data work.
- **After a rejection in the final round, apply for a similar role at the same company and message a recruiter there.** `[R26]` Say that you reached the final round and would like feedback. They may let you skip some steps (January 2026).
- `[2 Interviews and process]`
  - Employers prefer no hire to a bad hire, which leads to extra rounds. He thinks that many are not needed (October 2024).
  - In a worse market, interviews are slower, with more rounds and less feedback (May 2025).
  - A memorable achievement may give the manager something to talk about (December 2024).
  - A gap of two years or less is not a worry. Expect the question and answer it normally (August 2026).
  - If you changed a job title on the resume, you should be able to tell the manager your official title, and explain that you did the work of the other title and were called that inside the company (January 2026).
  - Interview processes at the largest technology companies differ, and others copy them in a year or two. The resume is the same everywhere (October 2026).
  - If you are told that you are too qualified for an internship, the employer fears that you will be difficult to work with (November 2026).
  - If you hold two full-time jobs at once, do not mention it if possible. Some managers see a mild warning sign (April 2025). He did not explain when it hurts.
  - With proof of discrimination, go to the EEOC (US Equal Employment Opportunity Commission). In the case he discussed, he thought the likelier cause was a resume that showed too little (November 2025).

Practice answers for other common questions, clothing and thank-you messages: Not covered in the videos.

## 9. Salary

- **Negotiate only when you have real leverage and know the number at which you will walk away.** `[R12]` Leverage means something that puts pressure on the employer. Work through these steps:
  1. Set your true minimum, including the benefits you must have. Do not use a number that would only be nice to have.
  2. Bring something you can define and prove. He names three: rent that rose by a percentage (15% in one example), another offer you can show (for example $2,000 more, with a promise to accept at once if they match it), or company shares you would give up.
  3. If they do not meet your minimum, leave.
  4. If asked for a figure, give the one you need. Do not write zero.
  - Support: about 11 notes, December 2025 to June 2026. The chapter has no salary negotiation notes before that.
  - Do not negotiate if you do not know your number, or if you need the job more than anything else (June 2026).
  - Why: Without a walk-away number you always lose. Your skills and years are already the reason for the offer. Leverage depends on how hard the role is to fill and how much the company would suffer without you. Negotiating can lose the offer for good. If you write zero, you may later have to decline an offer that is far too low.
  - New graduates: almost no leverage, even with impressive experience (June 2026).
  - Earlier: In December 2025 he had "rarely if ever" seen skills bring more money. In June 2026 he said "never".
  - Example:
    - Wrong: "I have strong skills and five years of experience, so I would like more."
    - Right: "I have a written offer that pays $3,000 more, and I can show it to you. If you match it, I will accept today."
    - What changed: the request rests on proof and gives the employer a clear result. The offer must be real.

### Said once or rarely

- `[2 Salary and market]`
  - Do not try to work out a person's salary from the resume alone. Place, experience and the state of the market decide it (March 2025).
  - In March 2025 he said to expect about 10 to 15% less than a couple of years earlier for the same position, above all in information technology.
  - Remote jobs are harder to find, pay less and have more competition (February 2025).
  - Remote work done abroad pays local rates in local currency, because of tax and law. He says US salaries outside the US have largely stopped (March 2025 and November 2026).
  - People abroad who want US pay should probably give one US location that matches their W-2 (the US yearly wage form), and check with an accountant (March 2025).
  - Pay far above the market can trap you. Other offers are lower, and you may lack the skills for higher roles (January 2026).
  - A new graduate is unlikely to earn $100,000 or more outside very expensive areas. Expect it after about two years or more (August 2026). Higher pay starts at around two years of experience (August 2026).
  - He predicts a shortage of mid-level developers in about 5 years, so developers with 5 or more years would earn much more (May 2026).
  - Fix the resume even in a good market, so that you can choose. Better pay and better workplaces are harder to get into (June 2026).
  - An intern should receive pay, but some internships give none. Nobody should expect an intern to rescue the company (March 2025).
  - AI has hurt graphic design and technical writing badly. In most other fields the main problem is work sent abroad (March 2026).

## 10. Job search points

All points in this part were said once or rarely.

- **Have a working and active LinkedIn profile.** `[R25]` Give it with the phone and email. Active means activity in about the last three weeks. The number of connections does not matter. 3 notes, February to August 2026, above all for remote roles. Why: Employers look for fake candidates and North Korean spies. A missing profile or a broken link is a warning sign.
- **Do not message strangers to ask for referrals.** `[R26]` About 4 notes, February to July 2026. Why: Strangers cannot vouch for you. They refuse, or they agree and do nothing. Be careful with people who praise networking and do not say what it is. For the one exception, see the final-round point in part 8.
- `[2 Job search and scams]`
  - Do not rewrite the resume for each posting. The role fills while you work, so you get fewer interviews (May 2025).
  - You do not need to ask ChatGPT for the top 10 skills in a posting (October 2024).
  - In LinkedIn's AI search, type the job title and "jobs with under 100 applicants". He dislikes this search (October 2026).
  - Office manager jobs are usually on-site. For remote work, look at secretary or admin assistant roles (December 2024).

## 11. Only for special readers

### For employers who write job postings

- **Put the actual pay in the posting, with the job type, duties, qualifications and number of positions.** `[R7]` When he graded postings, missing pay always cost points.
  - Support: about 17 notes, all from June to August 2024.
  - Why: Mostly not stated. He says California law requires it.
  - Limits: He does not judge the amount, because recruiters cannot change it. He said that a range $60,000 wide probably means the company aims for the middle, and that it misleads candidates.

### For people who send him a resume for a video review

- **Remove name, phone, email, address, LinkedIn and other identifying details, also in headers and footers.** `[R9]` This is a rule of his channel. Never apply it to a resume for a job application.
  - Support: about 14 notes, December 2024 to July 2026.
  - Why: To avoid making your private details public.
  - Limits: One honest miss is allowed. A resume that was not cleaned at all is not reviewed.
  - Earlier: It began as a request. By late November 2025 it was a reason to refuse.
- Said once or rarely: `[2 Submitting to his channel]`
  - You may send a resume again, but wait a week between submissions (April and May 2025).
  - He takes no payment for reviews, and donations do not make them faster (June 2025).
  - Send it in English, not as a JPEG image, with complete and true information (December 2025 to March 2026).
  - State the target role and main language when you submit (November 2024). `[2 Resume content]`

## Checklist

- [ ] Did the person confirm every fact, tool and reason, with nothing invented or guessed by an AI tool?
- [ ] Is the text free of AI prompts, AI replies, vague phrases and the repeated "keyword (parenthesis) description" pattern?
- [ ] Does the resume show the basic tools of the role first, with AI limited to the amount in the table in part 2?
- [ ] Is each AI item named by kind and tool, with the plain word "AI" and what it did?
- [ ] Is the resume free of hidden text and other tricks meant for software?
- [ ] Does the resume show minimum qualifications, with impressive and very technical points kept for the interview (unless it is for sales or director level)?
- [ ] Can a reader outside the field understand every line, with acronyms spelled out?
- [ ] Are "leveraged", "utilized", corporate language and praise of yourself gone?
- [ ] If the person speaks more than one language, is the true level of each stated near the top, not in bold?
- [ ] Has someone checked the spelling, including technology names?
- [ ] Are contact details correct, with a working LinkedIn link?
- [ ] Do jobs and internships show month and year?
- [ ] Are titles free of founder, owner, co-founder and CTO, unless an exception in part 6 applies?
- [ ] Is every statement about a degree true?
- [ ] Are references left off (unless required), and are hobbies (if any) at the very bottom?
- [ ] Before a salary negotiation: does the person have a walk-away number and proof they can show?
- [ ] If the person is outside the US, or applies to a government job, did you tell them the limits in part 5?
